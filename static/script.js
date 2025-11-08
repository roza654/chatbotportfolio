const chatBox = document.querySelector("#chat-box");
const userInput = document.querySelector("#user-input");
const sendBtn = document.querySelector("#send-btn");

function addMessage(sender, message) {
    const msgDiv = document.createElement("div");
    msgDiv.classList.add("message", sender);
    msgDiv.innerHTML = message;
    chatBox.appendChild(msgDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function speak(text) {
    const speech = new SpeechSynthesisUtterance();
    speech.text = text.replace(/<[^>]*>?/gm, '');
    speech.lang = "en-US";
    speech.rate = 1;
    speech.pitch = 1;
    window.speechSynthesis.speak(speech);
}

async function sendMessage() {
    const msg = userInput.value.trim();
    if (msg === "") return;

    addMessage("user", msg);
    userInput.value = "";

    const response = await fetch("/get_response", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: msg })
    });

    const data = await response.json();
    const botReply = data.reply;
    addMessage("bot", botReply);
    speak(botReply);
}

sendBtn.addEventListener("click", sendMessage);
userInput.addEventListener("keypress", function(e) {
    if (e.key === "Enter") sendMessage();
});
