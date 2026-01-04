const input = document.getElementById("input");
const micBtn = document.getElementById("mic");
const messages = document.getElementById("messages");

// 🔊 Озвучивание ответа
function speak(text) {
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = "ru-RU";
  speechSynthesis.speak(utterance);
}

// 📤 Отправка сообщения
async function sendMessage(text) {
  messages.innerHTML += `<div class="user">Ты: ${text}</div>`;

  const res = await fetch("/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text })
  });

  const data = await res.json();
  messages.innerHTML += `<div class="astraea">Астрея: ${data.reply}</div>`;

  speak(data.reply);
}

// ⌨️ Текстовый ввод
input.addEventListener("keydown", (e) => {
  if (e.key === "Enter") {
    sendMessage(input.value);
    input.value = "";
  }
});

// 🎤 Голосовой ввод
const SpeechRecognition =
  window.SpeechRecognition || window.webkitSpeechRecognition;

if (SpeechRecognition) {
  const recognition = new SpeechRecognition();
  recognition.lang = "ru-RU";
  recognition.continuous = false;

  micBtn.onclick = () => {
    recognition.start();
  };

  recognition.onresult = (event) => {
    const text = event.results[0][0].transcript;
    sendMessage(text);
  };
} else {
  micBtn.disabled = true;
  micBtn.innerText = "🚫";
}
