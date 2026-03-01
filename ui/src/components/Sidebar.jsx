import FileUpload from "./FileUpload";
import VoiceRecorder from "./VoiceRecorder";
import ThemeToggle from "./ThemeToggle";

export default function Sidebar({ mode, setMode, onFileUploaded, onVoiceText }) {
  return (
    <div className="w-64 hidden md:flex bg-white dark:bg-gray-950 shadow-md p-4 flex-col gap-6 border-r border-gray-200 dark:border-gray-800">
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold text-gray-900 dark:text-gray-100">
          CivicSaarthi
        </h1>
        <ThemeToggle />
      </div>

      {/* Modes */}
      <div>
        <p className="font-semibold mb-2 text-gray-800 dark:text-gray-100">
          Modes
        </p>
        <div className="flex flex-col gap-2">
          {[
            { id: "default", label: "Normal" },
            { id: "explain", label: "Explain Simply" },
            { id: "form", label: "Form Helper" },
            { id: "eligibility", label: "Eligibility Checker" },
          ].map((m) => (
            <button
              key={m.id}
              onClick={() => setMode(m.id)}
              className={`p-2 rounded text-left ${
                mode === m.id
                  ? "bg-blue-600 text-white"
                  : "bg-gray-200 hover:bg-gray-300"
              }`}
            >
              {m.label}
            </button>
          ))}
        </div>
      </div>

      {/* File Upload */}
      <FileUpload onUploaded={onFileUploaded} />

      {/* Voice Recorder */}
      <VoiceRecorder onTranscribed={onVoiceText} />

      <div className="mt-auto text-sm text-gray-500">
        © 2026 CivicSaarthi
      </div>
    </div>
  );
}
