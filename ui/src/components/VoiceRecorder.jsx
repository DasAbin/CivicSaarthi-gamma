import { useState, useRef } from "react";
import axios from "axios";

export default function VoiceRecorder({ onTranscribed }) {
  const [recording, setRecording] = useState(false);
  const mediaRecorderRef = useRef(null);
  const chunksRef = useRef([]);

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      mediaRecorderRef.current = new MediaRecorder(stream);

      mediaRecorderRef.current.ondataavailable = (e) => {
        chunksRef.current.push(e.data);
      };

      mediaRecorderRef.current.onstop = async () => {
        const blob = new Blob(chunksRef.current, { type: "audio/wav" });
        chunksRef.current = [];

        const form = new FormData();
        form.append("file", blob, "voice.wav");

        try {
          const res = await axios.post("http://localhost:8000/api/chat/voice", form, {
            headers: { "Content-Type": "multipart/form-data" },
          });

          if (res.data.query) {
            onTranscribed(res.data.query);
          }
        } catch (error) {
          console.error("Voice transcription error:", error);
        }

        // Stop all tracks
        stream.getTracks().forEach(track => track.stop());
      };

      mediaRecorderRef.current.start();
      setRecording(true);
    } catch (error) {
      console.error("Error accessing microphone:", error);
      alert("Could not access microphone. Please check permissions.");
    }
  };

  const stopRecording = () => {
    if (mediaRecorderRef.current && recording) {
      mediaRecorderRef.current.stop();
      setRecording(false);
    }
  };

  return (
    <div className="p-2 bg-white shadow rounded border">
      <p className="text-sm font-semibold">Voice Input</p>

      {!recording ? (
        <button
          onClick={startRecording}
          className="mt-2 px-3 py-1 bg-blue-600 text-white rounded"
        >
          Start Recording
        </button>
      ) : (
        <button
          onClick={stopRecording}
          className="mt-2 px-3 py-1 bg-red-600 text-white rounded"
        >
          Stop
        </button>
      )}
    </div>
  );
}
