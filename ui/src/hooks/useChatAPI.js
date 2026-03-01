// Simple hook placeholder for future API abstraction.
// Currently, ChatPage calls axios directly.

export function useChatAPI() {
  const sendText = async ({ query, mode = "default", tts = false }) => {
    const res = await fetch("http://localhost:8000/api/chat/text", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query, mode, tts }),
    });

    if (!res.ok) {
      throw new Error("Failed to contact chat API");
    }

    return res.json();
  };

  return { sendText };
}

