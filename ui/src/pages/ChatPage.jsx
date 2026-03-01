import { useState } from "react";
import Sidebar from "../components/Sidebar";
import ChatWindow from "../components/ChatWindow";
import axios from "axios";
import toast from "react-hot-toast";

export default function ChatPage() {
  const [messages, setMessages] = useState([]);
  const [mode, setMode] = useState("default");
  const [loading, setLoading] = useState(false);

  const sendMessage = async (text) => {
    if (!text.trim()) return;

    const userMsg = { role: "user", text };
    setMessages((prev) => [...prev, userMsg]);
    setLoading(true);

    try {
      const res = await axios.post("http://localhost:8000/api/chat/text", {
        query: text,
        mode,
      });

      const botMsg = {
        role: "assistant",
        text: res.data.answer,
        sources: res.data.sources,
        audio: res.data.audio,
      };

      setMessages((prev) => [...prev, botMsg]);
    } catch (e) {
      toast.error("Failed to connect to server");
      setMessages((prev) => [
        ...prev,
        { role: "assistant", text: "Error contacting server." },
      ]);
    }

    setLoading(false);
  };

  const handleUploaded = (msg) => {
    setMessages((prev) => [...prev, { role: "assistant", text: msg }]);
  };

  const handleVoiceText = (text) => {
    sendMessage(text);
  };

  return (
    <div className="w-full h-screen flex flex-col md:flex-row bg-gray-100 dark:bg-gray-900">
      <Sidebar
        setMode={setMode}
        mode={mode}
        onFileUploaded={handleUploaded}
        onVoiceText={handleVoiceText}
      />

      <ChatWindow
        messages={messages}
        loading={loading}
        onSend={sendMessage}
      />
    </div>
  );
}
