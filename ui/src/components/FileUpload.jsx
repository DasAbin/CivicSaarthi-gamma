import axios from "axios";
import { useState } from "react";
import toast from "react-hot-toast";

export default function FileUpload({ onUploaded }) {
  const [loading, setLoading] = useState(false);

  const uploadFile = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    setLoading(true);
    const form = new FormData();

    const ext = file.name.toLowerCase();

    try {
      if (ext.endsWith(".pdf")) {
        form.append("file", file);
        await axios.post("http://localhost:8000/api/chat/pdf", form, {
          headers: { "Content-Type": "multipart/form-data" },
        });
        toast.success(`PDF ${file.name} processed!`);
        onUploaded(`PDF ${file.name} processed.`);
      } else {
        form.append("file", file);
        await axios.post("http://localhost:8000/api/chat/image", form, {
          headers: { "Content-Type": "multipart/form-data" },
        });
        toast.success(`Image ${file.name} processed!`);
        onUploaded(`Image ${file.name} processed.`);
      }
    } catch (error) {
      toast.error("Failed to upload file");
      onUploaded(`Error uploading ${file.name}: ${error.message}`);
    }

    setLoading(false);
  };

  return (
    <div className="p-2 bg-white shadow rounded border">
      <p className="text-sm font-semibold mb-2">Upload PDF / Image</p>

      <input
        type="file"
        accept=".pdf, image/*"
        onChange={uploadFile}
        disabled={loading}
        className="text-sm"
      />

      {loading && (
        <p className="text-xs text-gray-500 italic mt-1">Processing...</p>
      )}
    </div>
  );
}
