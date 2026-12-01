// payments/server.js
// Curio AI payment service. Node 18+.
//
// Flow:  browser -> POST /api/checkout -> we create a Stripe Checkout Session -> browser redirects to Stripe
//        Stripe -> POST /webhook/stripe (signed) -> we grant access. The redirect back NEVER grants access.
//
// Stripe Checkout shows Visa/Mastercard/Amex cards, Google Pay, Apple Pay and more automatically,
// based on what you enable in Dashboard > Settings > Payment methods. No extra code needed.

import express from 'express';
import Stripe from 'stripe';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const {
  STRIPE_SECRET_KEY,
  STRIPE_WEBHOOK_SECRET,
  BASE_URL = 'http://localhost:4242',
  STRIPE_TAX, // set to "1" once Stripe Tax is configured (US sales tax)
  PORT = 4242,
} = process.env;

if (!STRIPE_SECRET_KEY) throw new Error('STRIPE_SECRET_KEY is not set');
const stripe = new Stripe(STRIPE_SECRET_KEY);

// Prices live on the server only. Never trust a price sent from the browser.
const PLANS = {
  pro: { name: 'Curio Pro', usd: 1500 },   // cents, placeholder price
  team: { name: 'Curio Team', usd: 4900 }, // cents, placeholder price
};

// ISO 3166-1 alpha-2 codes. The browser turns these into names with Intl.DisplayNames.
const COUNTRIES = (
  'US CA GB AU NZ IE DE FR ES IT NL BE LU AT CH SE NO DK FI IS PT PL CZ SK HU RO BG GR HR SI EE LV LT ' +
  'MT CY UA TR IL AE SA QA KW BH OM JO EG MA TN DZ NG GH KE UG TZ RW ET ZA SN CI CM ZM ZW BW NA MU ' +
  'IN PK BD LK NP SG MY TH VN PH ID JP KR TW HK CN MX BR AR CL CO PE UY EC CR PA DO JM TT'
).split(' ');

const app = express();

// 1) Webhook first, because Stripe's signature check needs the raw, untouched body.
const handled = new Set(); // swap for a database table (unique on session.id) in production

app.post('/webhook/stripe', express.raw({ type: 'application/json' }), async (req, res) => {
  let event;
  try {
    event = stripe.webhooks.constructEvent(req.body, req.headers['stripe-signature'], STRIPE_WEBHOOK_SECRET);
  } catch {
    return res.status(400).send('bad signature');
  }

  if (event.type === 'checkout.session.completed' || event.type === 'checkout.session.async_payment_succeeded') {
    const s = event.data.object;
    if (s.payment_status === 'paid' && !handled.has(s.id)) {
      const plan = PLANS[s.metadata?.plan];
      if (plan && s.amount_subtotal === plan.usd) {
        handled.add(s.id);
        await grantAccess({ userId: s.metadata.userId, plan: s.metadata.plan, country: s.metadata.country, sessionId: s.id });
      } else {
        console.error('amount or plan mismatch, not granting', s.id);
      }
    }
  }
  res.json({ received: true });
});

// 2) Everything else is normal JSON.
app.use(express.json({ limit: '10kb' }));
app.use(express.static(path.join(path.dirname(fileURLToPath(import.meta.url)), 'public')));

// tiny in-memory rate limit: 20 checkout attempts per IP per 10 minutes
const hits = new Map();
function limited(ip) {
  const now = Date.now();
  const recent = (hits.get(ip) || []).filter((t) => now - t < 600_000);
  recent.push(now);
  hits.set(ip, recent);
  return recent.length > 20;
}

app.get('/api/config', (_req, res) => {
  res.json({
    countries: COUNTRIES,
    defaultCountry: 'US',
    plans: Object.entries(PLANS).map(([id, p]) => ({ id, name: p.name, usd: p.usd })),
  });
});

app.post('/api/checkout', async (req, res) => {
  if (limited(req.ip)) return res.status(429).json({ error: 'Too many attempts, try again later.' });

  const { plan, country, email, userId } = req.body || {};
  const p = PLANS[plan];
  if (!p) return res.status(400).json({ error: 'Unknown plan.' });
  if (!COUNTRIES.includes(country)) return res.status(400).json({ error: 'Unknown country.' });
  if (typeof email !== 'string' || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) {
    return res.status(400).json({ error: 'Enter a valid email.' });
  }

  try {
    const session = await stripe.checkout.sessions.create({
      mode: 'payment',
      line_items: [{ quantity: 1, price_data: { currency: 'usd', unit_amount: p.usd, product_data: { name: p.name } } }],
      customer_email: email,
      billing_address_collection: 'required', // Checkout also collects the billing country; trust that one for tax
      client_reference_id: String(userId || ''),
      metadata: { plan, country, userId: String(userId || '') },
      success_url: `${BASE_URL}/pay.html?status=success`,
      cancel_url: `${BASE_URL}/pay.html?status=cancelled`,
      ...(STRIPE_TAX === '1' ? { automatic_tax: { enabled: true } } : {}),
    });
    res.json({ url: session.url });
  } catch (e) {
    console.error('stripe error:', e.message);
    res.status(502).json({ error: 'Could not start checkout. Try again.' });
  }
});

// Replace with your real logic (database write, call into the Curio backend, etc).
async function grantAccess({ userId, plan, country, sessionId }) {
  console.log(`GRANT plan=${plan} user=${userId} country=${country} session=${sessionId}`);
}

app.listen(PORT, () => console.log(`payments on ${BASE_URL}`));
