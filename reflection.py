import asyncio

from .reflection import Reflector, parse_critique


def fake_model(replies):
    """Returns canned replies in order, like a scripted actor."""
    it = iter(replies)

    async def gen(prompt: str) -> str:
        return next(it)

    return gen


def run(coro):
    return asyncio.run(coro)


def test_good_draft_passes_first_time():
    critic = fake_model(['{"passed": true, "score": 0.95, "issues": []}'])
    r = Reflector(generate=fake_model([]), critic_generate=critic)
    out = run(r.run("say hi", "Hi!"))
    assert out.verified and out.rounds == 0 and out.final == "Hi!"


def test_bad_draft_gets_revised_then_passes():
    critic = fake_model([
        '{"passed": false, "score": 0.3, "issues": ["too vague"]}',
        '{"passed": true, "score": 0.9, "issues": []}',
    ])
    writer = fake_model(["A much better answer."])
    out = run(Reflector(writer, critic).run("q", "meh"))
    assert out.verified and out.rounds == 1 and out.final == "A much better answer."


def test_syntax_error_blocks_pass_even_if_critic_approves():
    bad = "```python\ndef f(:\n```"
    critic = fake_model(['{"passed": true, "score": 1.0, "issues": []}'] * 3)
    writer = fake_model(["```python\ndef f():\n    pass\n```"])
    out = run(Reflector(writer, critic).run("write f", bad))
    assert out.final.startswith("```python\ndef f():")


def test_broken_critic_sends_draft_unverified():
    out = run(Reflector(fake_model([]), fake_model(["lol no json"])).run("q", "draft"))
    assert not out.verified and out.final == "draft"


def test_loop_is_bounded():
    critic = fake_model(['{"passed": false, "score": 0.2, "issues": ["bad"]}'] * 10)
    writer = fake_model(["v1", "v2", "v3", "v4"])
    out = run(Reflector(writer, critic, max_rounds=2).run("q", "v0"))
    assert out.rounds == 2 and not out.verified


def test_parse_critique_handles_fences():
    c = parse_critique('```json\n{"passed": true, "score": 0.9, "issues": []}\n```')
    assert c.ok and c.passed
