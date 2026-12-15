const chatBox = document.getElementById("chat-box");
const input = document.getElementById("user-input");
const form = document.getElementById("chat-form");
const status = document.getElementById("status");
const sendButton = document.getElementById("send-button");
const clearButton = document.getElementById("clear-button");
const providerSelect = document.getElementById("provider");

let history = [];

function addMessage(role, content) {
    const message = document.createElement("div");

    message.className = `message ${role}`;
    message.textContent = content;

    chatBox.appendChild(message);
    chatBox.scrollTop = chatBox.scrollHeight;
}

form.addEventListener("submit", async function (event) {
    event.preventDefault();

    const prompt = input.value.trim();

    if (!prompt || sendButton.disabled) return;

    addMessage("user", prompt);

    input.value = "";
    sendButton.disabled = true;
    clearButton.disabled = true;
    providerSelect.disabled = true;
    status.textContent = "AI is generating a response...";

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                provider: providerSelect.value,
                prompt: prompt,
                history: history.slice(-20)
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                typeof data.detail === "string"
                    ? data.detail
                    : "Request failed"
            );
        }

        addMessage("assistant", data.answer);

        history.push({
            role: "user",
            content: prompt
        });

        history.push({
            role: "assistant",
            content: data.answer
        });

        status.textContent =
            `Response: ${data.duration}s | ` +
            `Tokens: ${data.tokens} | ` +
            `Reason: ${data.done_reason}`;

    } catch (error) {
        addMessage("assistant", "Error: " + error.message);
        status.textContent = "Request failed.";

    } finally {
        sendButton.disabled = false;
        clearButton.disabled = false;
        providerSelect.disabled = false;
        input.focus();
    }
});

clearButton.addEventListener("click", function () {
    history = [];
    chatBox.replaceChildren();
    status.textContent = "";

    addMessage(
        "assistant",
        "Conversation cleared. How can I help you?"
    );
});