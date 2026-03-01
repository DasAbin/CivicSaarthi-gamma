import { useState, useEffect, useRef } from "react";
import MessageBubble from "./MessageBubble";

export default function ChatWindow({ messages, loading, onSend }) {
  const [input, setInput] = useState("");
  const bottomRef = useRef(null);

  const send = () => {
    onSend(input);
    setInput("");
  };

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  return (
    <div className="flex-1 flex flex-col bg-white/40 dark:bg-gray-800/40 backdrop-blur-md">
      {/* messages */}
      <div className="flex-1 p-4 overflow-y-auto flex flex-col gap-4">
        {messages.map((msg, i) => (
          <MessageBubble
            key={i}
            role={msg.role}
            text={msg.text}
            sources={msg.sources}
            audio={msg.audio}
          />
        ))}

        {loading && (
          <div className="flex gap-1 text-gray-500 dark:text-gray-300">
            <span className="animate-bounce">●</span>
            <span className="animate-bounce [animation-delay:150ms]">●</span>
            <span className="animate-bounce [animation-delay:300ms]">●</span>
          </div>
        )}

        <div ref={bottomRef}></div>
      </div>

      {/* input box */}
      <div className="p-4 bg-white dark:bg-gray-900 flex gap-3 border-t dark:border-gray-700">
        <input
          className="flex-1 border dark:border-gray-600 rounded p-2 bg-gray-50 dark:bg-gray-800 text-gray-900 dark:text-gray-100"
          placeholder="Ask something..."
          value={input}
          onKeyDown={(e) => e.key === "Enter" && send()}
          onChange={(e) => setInput(e.target.value)}
        />
        <button
          onClick={send}
          className="px-4 bg-blue-600 text-white rounded hover:bg-blue-700"
        >
          Send
        </button>
      </div>
    </div>
  );
}

