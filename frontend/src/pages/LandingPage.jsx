import { useState } from "react";
import { useNavigate } from "react-router-dom";

const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

// List of games currently in the corpus
const SUPPORTED_GAMES = [
  "Celeste",
  "Dark Souls",
  "Dead Cells",
  "Destiny 2",
  "Devil May Cry 5",
  "Elden Ring",
  "Factorio",
  "Hades",
  "Hearthstone",
  "Hollow Knight",
  "Minecraft",
  "Monster Train",
  "Ori",
  "Overwatch",
  "Path of Exile",
  "Slay The Spire",
  "Starcraft 2",
  "Super Meat Boy",
  "Terraria",
  "Witcher 3",
];

function LandingPage() {
  const navigate = useNavigate();

  const [showForm, setShowForm] = useState(false);
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [errorMsg, setErrorMsg] = useState("");

  const handleGetStartedClick = () => {
    setShowForm(true);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (submitting) return;

    const trimmedName = name.trim();
    const trimmedEmail = email.trim();
    const isAnonymous = !trimmedName && !trimmedEmail;

    setSubmitting(true);
    setErrorMsg("");

    try {
      const res = await fetch(`${API_URL}/user`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          name: trimmedName || null,
          email: trimmedEmail || null,
        }),
      });

      if (!res.ok) {
        throw new Error(`HTTP ${res.status}`);
      }

      const data = await res.json();

      try {
        window.localStorage.setItem("gdai_user", JSON.stringify(data));
      } catch (e) {
        // ignore storage errors
      }

      navigate("/chat");
    } catch (err) {
      console.error(err);

      if (isAnonymous) {
        // Fallback: allow anonymous users to continue even if backend fails
        const guestUser = {
          user_id:
            window.crypto && window.crypto.randomUUID
              ? window.crypto.randomUUID()
              : Math.random().toString(36).slice(2),
          name: "Guest",
          email: null,
        };

        try {
          window.localStorage.setItem("gdai_user", JSON.stringify(guestUser));
        } catch (e) {
          // ignore storage errors
        }

        navigate("/chat");
      } else {
        setErrorMsg("Could not start session. Please try again.");
      }
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="landing-container">
      <header className="landing-header">
        <h1 className="brand">GameDesign.AI</h1>
        <p className="tagline">
          Ask deep, practical questions about game design — mechanics, systems,
          balance, and more.
        </p>
      </header>

      <main className="landing-main">
        <div className="landing-card">
          {!showForm && (
            <>
              <h2>Understand game design like a pro.</h2>
              <p>
                Powered by a curated game design corpus and AI. Get structured,
                grounded answers instead of random forum threads.
              </p>

              <div className="game-list-container">
                <p className="game-list-title">
                  Currently trained on{" "}
                  <strong>{SUPPORTED_GAMES.length}</strong> games:
                </p>
                <div className="game-list">
                  {SUPPORTED_GAMES.map((game) => (
                    <span key={game} className="game-pill">
                      {game}
                    </span>
                  ))}
                </div>
                <p className="game-list-subtitle">
                  We’ll keep expanding this library over time.
                </p>
              </div>

              <button
                className="primary-button"
                type="button"
                onClick={handleGetStartedClick}
              >
                Get Started
              </button>
            </>
          )}

          {showForm && (
            <form onSubmit={handleSubmit}>
              <h2>Start your session</h2>
              <p
                style={{
                  color: "#e5e7eb",
                  fontSize: "0.9rem",
                  marginBottom: "12px",
                }}
              >
                You can optionally share your name and email, or continue without
                filling anything.
              </p>

              <div style={{ textAlign: "left", marginTop: "8px" }}>
                <label
                  style={{
                    display: "block",
                    marginBottom: "4px",
                    fontSize: "0.9rem",
                  }}
                >
                  Name (optional)
                </label>
                <input
                  type="text"
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  className="chat-input"
                  style={{ width: "100%", marginBottom: "12px" }}
                  placeholder="e.g., Sandeep"
                />

                <label
                  style={{
                    display: "block",
                    marginBottom: "4px",
                    fontSize: "0.9rem",
                  }}
                >
                  Email (optional)
                </label>
                <input
                  type="email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  className="chat-input"
                  style={{ width: "100%", marginBottom: "16px" }}
                  placeholder="you@example.com"
                />
              </div>

              {errorMsg && <div className="error-banner">{errorMsg}</div>}

              <button
                className="primary-button"
                type="submit"
                disabled={submitting}
                style={{ marginTop: "8px" }}
              >
                {submitting ? "Starting..." : "Continue to chat"}
              </button>
            </form>
          )}
        </div>
      </main>

      <footer className="landing-footer">
        <span>GameDesign.AI · Early prototype</span>
      </footer>
    </div>
  );
}

export default LandingPage;
