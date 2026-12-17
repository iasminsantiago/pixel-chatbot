const messagesEl = document.getElementById("messages");
const formEl = document.getElementById("chat-form");
const inputEl = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const resetBtn = document.getElementById("reset-btn");

let sessionId = crypto.randomUUID();

function addMessage(text, type) {
  const div = document.createElement("div");
  div.className = `message ${type}`;
  div.textContent = text;
  messagesEl.appendChild(div);
  messagesEl.scrollTop = messagesEl.scrollHeight;
  return div;
}

formEl.addEventListener("submit", async (event) => {
  event.preventDefault();
  const message = inputEl.value.trim();
  if (!message) return;

  addMessage(message, "user");
  inputEl.value = "";
  inputEl.disabled = true;
  sendBtn.disabled = true;

  const loadingEl = addMessage("Digitando...", "bot loading");

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        session_id: sessionId,
        message,
      }),
    });

    const data = await response.json();
    loadingEl.remove();

    if (!response.ok) {
      addMessage(data.detail || "Erro ao responder.", "bot error");
      return;
    }

    addMessage(data.reply, "bot");
  } catch (err) {
    loadingEl.remove();
    addMessage("Falha de conexão com o servidor.", "bot error");
  } finally {
    inputEl.disabled = false;
    sendBtn.disabled = false;
    inputEl.focus();
  }
});

resetBtn.addEventListener("click", async () => {
  await fetch(`/api/reset?session_id=${encodeURIComponent(sessionId)}`, {
    method: "POST",
  });
  sessionId = crypto.randomUUID();
  messagesEl.innerHTML = "";
  addMessage("Conversa reiniciada! Como posso te ajudar?", "bot");
});
