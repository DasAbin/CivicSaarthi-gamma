import SourceCard from "./SourceCard";

export default function MessageBubble({ role, text, sources, audio }) {
  const isUser = role === "user";

  return (
    <div className={`flex flex-col ${isUser ? "items-end" : "items-start"}`}>
      <div
        className={`p-3 rounded-2xl max-w-xl shadow transition-all duration-300 transform ${
          isUser
            ? "bg-blue-600 text-white translate-x-1"
            : "bg-white dark:bg-gray-700 dark:text-gray-100 border dark:border-gray-600 shadow-sm"
        }`}
      >
        {text}
      </div>

      {audio && (
        <audio controls className="mt-2">
          <source src={`http://localhost:8000${audio}`} />
        </audio>
      )}

      {sources && sources.length > 0 && (
        <div className="mt-2 flex flex-col gap-2">
          {sources.map((s, i) => (
            <SourceCard key={i} source={s} />
          ))}
        </div>
      )}
    </div>
  );
}
