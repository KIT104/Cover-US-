const apiUrl = "/chat";
const messages = document.getElementById("messages");
const messageInput = document.getElementById("messageInput");
const sendButton = document.getElementById("sendButton");
const errorMessage = document.getElementById("errorMessage");

messageInput.focus();

sendButton.addEventListener("click", () => handleSend());
messageInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    handleSend();
  }
});

async function handleSend() {
  const message = messageInput.value.trim();
  errorMessage.textContent = "";

  if (!message) {
    errorMessage.textContent = "メッセージを入力してください。";
    return;
  }

  addMessageBubble(message, "user");
  messageInput.value = "";
  toggleLoading(true);

  try {
    const response = await fetch(apiUrl, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.status}`);
    }

    const data = await response.json();
    addAssistantBubble(data);
  } catch (error) {
    showError(error.message);
  } finally {
    toggleLoading(false);
  }
}

function addMessageBubble(text, role) {
  const bubble = document.createElement("div");
  bubble.className = `message-bubble ${role}`;
  bubble.innerHTML = `<p>${escapeHtml(text)}</p>`;
  messages.appendChild(bubble);
  scrollToBottom();
}

function addAssistantBubble(data) {
  const wrapper = document.createElement("div");
  wrapper.className = "message-bubble assistant";

  const replyHtml = `<div class="assistant-reply"><p>${escapeHtml(data.reply)}</p></div>`;
  const disclaimerHtml = `<div class="assistant-disclaimer">${escapeHtml(data.disclaimer)}</div>`;
  const analysisHtml = renderAnalysisCard(data.analysis);

  wrapper.innerHTML = `${replyHtml}${disclaimerHtml}${analysisHtml}`;
  messages.appendChild(wrapper);
  scrollToBottom();
}

function renderAnalysisCard(analysis) {
  const metrics = { ...(analysis.metrics || {}) };
  const series = Array.isArray(metrics.series) ? metrics.series : null;
  if (series) {
    delete metrics.series;
  }

  const metricRows = Object.entries(metrics).map(
    ([key, value]) => `
      <div class="metric-row">
        <span class="metric-key">${escapeHtml(key)}</span>
        <span class="metric-value">${escapeHtml(String(value))}</span>
      </div>`
  ).join("");

  return `
    <div class="analysis-card">
      <div class="analysis-header">
        <div>
          <p class="analysis-label">Analysis result</p>
          <p class="analysis-meta">${escapeHtml(analysis.location)} · ${escapeHtml(analysis.period)} · ${escapeHtml(analysis.analysis_type)}</p>
        </div>
        <span class="analysis-trend">${escapeHtml(analysis.trend)}</span>
      </div>
      <div class="metrics-grid">
        ${metricRows}
      </div>
      ${series ? renderSeriesTable(series) : ""}
      <p class="analysis-summary">${escapeHtml(analysis.summary)}</p>
    </div>`;
}

function renderSeriesTable(series) {
  const rows = series.map(entry => `
      <tr>
        <td>${escapeHtml(String(entry.year))}</td>
        <td>${escapeHtml(String(entry.red_band))}</td>
        <td>${escapeHtml(String(entry.nir_band))}</td>
        <td>${escapeHtml(String(entry.ndvi))}</td>
      </tr>`
  ).join("");

  return `
    <div class="series-table-wrapper">
      <div class="series-table-title">NDVI 時系列データ</div>
      <table class="series-table">
        <thead>
          <tr>
            <th>Year</th>
            <th>Red</th>
            <th>NIR</th>
            <th>NDVI</th>
          </tr>
        </thead>
        <tbody>
          ${rows}
        </tbody>
      </table>
    </div>`;
}

function toggleLoading(isLoading) {
  sendButton.disabled = isLoading;
  sendButton.textContent = isLoading ? "Sending..." : "Send";
  sendButton.classList.toggle("loading", isLoading);
}

function showError(message) {
  const errorCard = document.createElement("div");
  errorCard.className = "error-card";
  errorCard.textContent = message;
  messages.appendChild(errorCard);
  scrollToBottom();
}

function scrollToBottom() {
  messages.scrollTop = messages.scrollHeight;
}

function escapeHtml(text) {
  return text
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/\"/g, "&quot;")
    .replace(/'/g, "&#39;");
}
