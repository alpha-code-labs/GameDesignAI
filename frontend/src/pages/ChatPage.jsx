import { useEffect, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";

const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

function ChatPage() {
  const navigate = useNavigate();

  const [messages, setMessages] = useState([
    {
      role: "assistant",
      content: "Ask any information about any game design?",
    },
  ]);

  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const chatWindowRef = useRef(null);

  // Load user info from localStorage
  let user = null;
  try {
    const stored = window.localStorage.getItem("gdai_user");
    if (stored) user = JSON.parse(stored);
  } catch (_) {}

  // Auto-scroll on new messages
  useEffect(() => {
    if (chatWindowRef.current) {
      chatWindowRef.current.scrollTop = chatWindowRef.current.scrollHeight;
    }
  }, [messages]);

  const sendMessage = async () => {
    if (!input.trim() || loading) return;

    const userMessage = { role: "user", content: input };
    setMessages((prev) => [...prev, userMessage]);
    setInput("");
    setLoading(true);

    try {
      const res = await fetch(`${API_URL}/query`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          question: userMessage.content,
          user_id: user?.user_id || null,
        }),
      });

      const data = await res.json();

      const assistantMessage = {
        role: "assistant",
        content: data.answer,
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } catch (err) {
      console.error(err);
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: "Something went wrong. Please try again.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  const handleEndChat = () => {
    // Optional: clear local storage
    try {
      window.localStorage.removeItem("gdai_user");
    } catch (_) {}

    navigate("/");
  };

  return (
    <div className="chat-page">
      <header className="chat-header">
        <h2 style={{ margin: 0 }}>GameDesign.AI</h2>
        <span className="chat-subtitle">Your personal game design assistant</span>

        <button className="end-chat-button" onClick={handleEndChat}>
          End Chat
        </button>
      </header>

      <main className="chat-main">
        <div className="chat-window" ref={chatWindowRef}>
          {messages.map((m, i) => (
            <div
              key={i}
              className={`chat-bubble ${m.role}`}
            >
              {m.content}
            </div>
          ))}

          {loading && (
            <div className="chat-bubble assistant loading">
              Thinking…
            </div>
          )}
        </div>

        <div className="chat-input-row">
          <input
            className="chat-input"
            type="text"
            placeholder="Type your game design question..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyPress}
          />
          <button
            className="primary-button send-button"
            onClick={sendMessage}
            disabled={loading}
          >
            Send
          </button>
        </div>
      </main>
    </div>
  );
}

export default ChatPage;
