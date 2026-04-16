import { useState } from "react";
import { uploadDocument } from "../../services/api";

export default function UploadPanel() {
  const [file, setFile] = useState(null);
  const [status, setStatus] = useState("");

  const handleUpload = async () => {
    if (!file) return;

    setStatus("Uploading...");

    try {
      const result = await uploadDocument(file);

      if (result.error) {
        setStatus("Error: " + result.error);
      } else {
        setStatus(`Stored ${result.details.chunks_stored} chunks ✅`);
      }
    } catch {
      setStatus("Upload failed ❌");
    }
  };

  return (
    <div className="p-4 border-b flex items-center justify-between bg-white">

      {/* File Info */}
      <div className="flex items-center gap-3">

        {/* Hidden Input */}
        <input
          type="file"
          accept=".pdf"
          id="fileUpload"
          className="hidden"
          onChange={(e) => setFile(e.target.files[0])}
        />

        {/* Custom Button */}
        <label
          htmlFor="fileUpload"
          className="cursor-pointer px-3 py-1 border rounded hover:bg-gray-100"
        >
          {file ? "Change File" : "Choose PDF"}
        </label>

        {/* File Name */}
        {file && (
          <span className="text-sm text-gray-700">
            📄 {file.name}
          </span>
        )}
      </div>

      {/* Upload Button */}
      <button
        onClick={handleUpload}
        disabled={!file}
        className="px-4 py-1 bg-blue-500 text-white rounded disabled:bg-gray-300"
      >
        Upload
      </button>

      {/* Status */}
      {status && (
        <span className="text-sm text-gray-600 ml-4">
          {status}
        </span>
      )}
    </div>
  );
}