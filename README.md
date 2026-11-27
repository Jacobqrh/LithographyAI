
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Curio AI</title>

<style>
:root {
    --bg: #10110f;
    --sidebar: #171815;
    --surface: #20211d;
    --yellow: #f5d547;
    --text: #f5f5ef;
    --muted: #92948b;
    --border: #30312b;
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    background: var(--bg);
    color: var(--text);
    font-family: Arial, sans-serif;
    height: 100vh;
}

.app {
    display: flex;
    height: 100vh;
}

/* SIDEBAR */

.sidebar {
    width: 260px;
    background: var(--sidebar);
    border-right: 1px solid var(--border);
    padding: 25px 17px;
    display: flex;
    flex-direction: column;
}

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 35px;
}

.logo {
    width: 48px;
    height: 48px;
    background: var(--yellow);
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #17150b;
    font-size: 28px;
    font-weight: bold;
    position: relative;
}

.logo::after {
    content: "?";
    position: absolute;
    top: -8px;
    right: -7px;
    background: #fff;
    width: 17px;
    height: 17px;
    border-radius: 50%;
    font-size: 12px;
    text-align: center;
}

.brand h2 {
    font-size: 22px;
}

.brand span {
    color: var(--yellow);
}

.new-chat {
    background: #29291f;
    color: var(--yellow);
    border: 1px solid #49432a;
    padding: 14px;
    border-radius: 11px;
    cursor: pointer;
    text-align: left;
    margin-bottom: 30px;
}

.new-chat:hover {
    background: #393522;
}

.section {
    color: var(--muted);
    font-size: 11px;
    letter-spacing: 2px;
    margin-bottom: 15px;
}

.history {
    color: #b8b9b1;
    font-size: 14px;
}

.history div {
    padding: 12px;
    border-radius: 8px;
    cursor: pointer;
}

.history div:hover {
    background: var(--surface);
}

.sidebar-bottom {
    margin-top: auto;
    color: var(--muted);
    font-size: 12px;
}

/* MAIN AREA */

.main {
    flex: 1;
    display: flex;
    flex-direction: column;
    min-width: 0;
}

.topbar {
    height: 72px;
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 30px;
}

.model {
    background: var(--surface);
    border: 1px solid var(--border);
    color: white;
    padding: 11px 15px;
    border-radius: 9px;
}

.status {
    color: var(--muted);
    font-size: 12px;
}

/* WELCOME SCREEN */

.workspace {
    width: min(820px, 90%);
    margin: auto;
    text-align: center;
    display: flex;
    flex-direction: column;
    flex: 1;
    min-height: 0;
}

.welcome {
    margin: auto 0;
}

.big-logo {
    width: 85px;
    height: 85px;
    border-radius: 28px;
    background: var(--yellow);
    color: #17150b;
    display: grid;
    place-items: center;
    font-size: 48px;
    font-weight: bold;
    margin: 0 auto 25px;
    box-shadow: 0 0 45px #f5d54722;
}

h1 {
    font-size: 38px;
    margin-bottom: 15px;
}

h1 span {
    color: var(--yellow);
}

.description {
    color: var(--muted);
    line-height: 1.7;
    font-size: 14px;
}

/* SUGGESTIONS */

.suggestions {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
    margin-top: 35px;
}

.suggestion {
    background: var(--sidebar);
    border: 1px solid var(--border);
    color: white;
    padding: 18px;
    border-radius: 12px;
    cursor: pointer;
    text-align: left;
}

.suggestion:hover {
    border-color: var(--yellow);
}

.suggestion strong {
    display: block;
    margin-bottom: 8px;
}

.suggestion small {
    color: var(--muted);
}

/* CHAT */

.chat {
    display: none;
    flex: 1;
    overflow-y: auto;
    text-align: left;
    padding: 30px 0;
}

.message {
    margin-bottom: 25px;
    line-height: 1.7;
}

.message .name {
    color: var(--yellow);
    font-weight: bold;
    font-size: 13px;
    margin-bottom: 7px;
}

.message p {
    white-space: pre-wrap;
}

/* INPUT */

.input-area {
    padding: 20px 0;
    margin-top: auto;
}

.input-box {
    background: var(--sidebar);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 15px;
    display: flex;
    align-items: flex-end;
    gap: 10px;
}

.input-box:focus-within {
    border-color: var(--yellow);
}

textarea {
    flex: 1;
    background: transparent;
    color: white;
    border: none;
    outline: none;
    resize: none;
    font-size: 15px;
    min-height: 35px;
    max-height: 150px;
}

textarea::placeholder {
    color: var(--muted);
}

.send {
    background: var(--yellow);
    border: none;
    border-radius: 9px;
    width: 38px;
    height: 38px;
    cursor: pointer;
    font-size: 20px;
    font-weight: bold;
}

.send:hover {
    background: #ffe77c;
}

.footer {
    color: var(--muted);
    font-size: 11px;
    margin-top: 12px;
}

/* MOBILE */

@media(max-width: 700px) {
    .sidebar {
        width: 65px;
        padding: 15px 8px;
    }

    .brand h2,
    .new-chat span,
    .section,
    .history,
    .sidebar-bottom {
        display: none;
    }

    .brand {
        margin-bottom: 30px;
    }

    .logo {
        width: 43px;
        height: 43px;
    }

    .new-chat {
        padding: 12px;
    }

    .status {
        display: none;
    }

    .suggestions {
        grid-template-columns: 1fr;
    }

    h1 {
        font-size: 28px;
    }
}
</style>
</head>

<body>

<div class="app">

    <!-- SIDEBAR -->

    <aside class="sidebar">

        <div class="brand">
            <div class="logo">?</div>
            <h2>curio<span>.</span></h2>
        </div>

        <button class="new-chat" onclick="newChat()">
            <span>＋ New conversation</span>
        </button>

        <div class="section">WORKSPACE</div>

        <div class="history" id="history">
            <div>Getting started</div>
        </div>

        <div class="sidebar-bottom">
            ● Local AI workspace
        </div>

    </aside>

    <!-- MAIN -->

    <main class="main">

        <header class="topbar">

            <button class="model">
                🟡 Curio Base ▾
            </button>

            <div class="status">
                Independent AI · Local deployment
            </div>

        </header>

        <section class="workspace">

            <!-- WELCOME -->

            <div class="welcome" id="welcome">

                <div class="big-logo">?</div>

                <h1>
                    Stay curious.
                    <span>Build anything.</span>
                </h1>

                <p class="description">
                    Your intelligent assistant, designed to learn,
                    reason and automate tasks.
                    <br>
                    What shall we explore today?
                </p>

                <div class="suggestions">

                    <button class="suggestion"
                    onclick="suggest('Explain how you work.')">
                        <strong>✳ Explore Curio</strong>
                        <small>Discover your AI assistant</small>
                    </button>

                    <button class="suggestion"
                    onclick="suggest('Help me build an automation.')">
                        <strong>⌘ Automation</strong>
                        <small>Build intelligent workflows</small>
                    </button>

                    <button class="suggestion"
                    onclick="suggest('Explain how AI models learn.')">
                        <strong>◈ Learning</strong>
                        <small>Explore model intelligence</small>
                    </button>

                    <button class="suggestion"
                    onclick="suggest('Help me write Python code.')">
                        <strong>{ } Coding</strong>
                        <small>Build something new</small>
                    </button>

                </div>

            </div>

            <!-- CHAT -->

            <div class="chat" id="chat"></div>

            <!-- INPUT -->

            <div class="input-area">

                <div class="input-box">

                    <textarea
                    id="prompt"
                    placeholder="Ask Curio anything..."
                    rows="1"></textarea>

                    <button class="send" onclick="sendMessage()">
                        ↑
                    </button>

                </div>

                <div class="footer">
                    Curio AI · Local model connection coming next
                </div>

            </div>

        </section>

    </main>

</div>

<script>

const promptInput = document.getElementById("prompt");
const welcome = document.getElementById("welcome");
const chat = document.getElementById("chat");

function suggest(text) {
    promptInput.value = text;
    promptInput.focus();
}

function addMessage(name, text) {

    const message = document.createElement("div");
    message.className = "message";

    const label = document.createElement("div");
    label.className = "name";
    label.textContent = name;

    const content = document.createElement("p");
    content.textContent = text;

    message.appendChild(label);
    message.appendChild(content);

    chat.appendChild(message);

    chat.scrollTop = chat.scrollHeight;
}

function sendMessage() {

    const text = promptInput.value.trim();

    if (!text) return;

    welcome.style.display = "none";
    chat.style.display = "block";

    addMessage("YOU", text);

    addMessage(
        "CURIO",
        "Your interface is working! The actual AI model has not been connected yet. We will connect it to your local model in the next development stage."
    );

    promptInput.value = "";
    promptInput.style.height = "35px";

}

function newChat() {

    chat.innerHTML = "";

    chat.style.display = "none";
    welcome.style.display = "block";

    promptInput.value = "";

}

promptInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter" && !event.shiftKey) {

        event.preventDefault();
        sendMessage();

    }

});

promptInput.addEventListener("input", function() {

    this.style.height = "auto";
    this.style.height = Math.min(this.scrollHeight, 150) + "px";

});

</script>

</body>
</html>
