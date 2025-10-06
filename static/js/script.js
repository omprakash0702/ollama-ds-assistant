document.getElementById("ask-btn").addEventListener("click", askQuestion);
document.getElementById("question").addEventListener("keypress", function(e) {
  if (e.key === "Enter") askQuestion();
});

async function askQuestion() {
  const question = document.getElementById("question").value.trim();
  if (!question) return;

  const chatBox = document.getElementById("chat-box");
  chatBox.innerHTML += `<div class="user-msg">🧑 ${question}</div>`;
  document.getElementById("question").value = "";

  chatBox.innerHTML += `<div class="bot-msg">🤔 Thinking...</div>`;
  chatBox.scrollTop = chatBox.scrollHeight;

  try {
    const res = await axios.post("/api/ask", { question });
    const answer = res.data.answer;
    chatBox.lastChild.innerHTML = `🤖 ${answer}`;
  } catch {
    chatBox.lastChild.innerHTML = "⚠️ Error fetching response.";
  }

  chatBox.scrollTop = chatBox.scrollHeight;
}
