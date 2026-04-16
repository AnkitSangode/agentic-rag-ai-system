import { useState } from "react";
import ChatMessage from "./components/ChatMessages";

export default function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

  // 🔥 Upload
  const handleUpload = async () => {
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    await fetch("http://localhost:8000/upload", {
      method: "POST",
      body: formData,
    });

    alert("✅ Document uploaded");
  };

  // 🔥 Send Message
  const handleSend = async () => {
    if (!input.trim()) return;

    const userMessage = { role: "user", content: input };
    setMessages((prev) => [...prev, userMessage]);

    setInput("");
    setLoading(true);

    const aiMessage = {
      role: "assistant",
      content: "",
      sources: [],
    };

    setMessages((prev) => [...prev, aiMessage]);

    const response = await fetch("http://localhost:8000/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ query: input }),
    });

    const reader = response.body.getReader();
    const decoder = new TextDecoder();

    let buffer = "";

    while (true) {
      const { done, value } = await reader.read();
      if (done) break;

      const chunk = decoder.decode(value);
      buffer += chunk;

      if (buffer.includes("__SOURCES__:")) {
        const [text, sourcesPart] = buffer.split("__SOURCES__:");

        setMessages((prev) => {
          const updated = [...prev];
          updated[updated.length - 1].content = text;

          try {
            updated[updated.length - 1].sources = JSON.parse(sourcesPart);
          } catch (e) {
            console.error("Source parsing error", e);
          }

          return updated;
        });
      } else {
        setMessages((prev) => {
          const updated = [...prev];
          updated[updated.length - 1].content = buffer;
          return updated;
        });
      }
    }

    setLoading(false);
  };

  return (
    <div className="flex flex-col h-screen bg-linear-to-br from-gray-50 via-white to-gray-100">

      {/* 🔥 HEADER */}
      <div className="flex items-center justify-between px-6 py-3 bg-white/80 backdrop-blur-md border-b shadow-sm sticky top-0 z-10">

        <div className="flex items-center gap-3">
          <label className="cursor-pointer flex items-center gap-2 px-3 py-2 border border-gray-200 rounded-lg bg-gray-50 hover:bg-gray-100 transition">
            <span>📄</span>
            <span className="text-sm">
              {file ? file.name : "Choose PDF"}
            </span>
            <input
              type="file"
              className="hidden"
              onChange={(e) => setFile(e.target.files[0])}
            />
          </label>

          <button
            onClick={handleUpload}
            className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 hover:shadow-md transition"
          >
            Upload
          </button>
        </div>

        <div className="text-sm text-gray-500 font-medium">
          Agentic RAG 🚀
        </div>
      </div>

      {/* 🔥 CHAT AREA */}
      <div className="flex-1 overflow-y-auto px-4 py-6">
        <div className="max-w-4xl mx-auto w-full space-y-6">

          {/* 🔥 EMPTY STATE */}
          {messages.length === 0 && (
            <div className="flex items-center justify-center h-[70vh]">
              <div className="bg-white border border-gray-200 shadow-[0_10px_40px_rgba(0,0,0,0.08)] rounded-2xl p-8 text-center max-w-lg w-full">

                <h1 className="text-3xl font-bold mb-3 text-gray-800">
                  Agentic RAG Assistant 🚀
                </h1>

                <p className="text-base mb-6 text-gray-500">
                  Upload a document and ask questions about it
                </p>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-3">

                  <button
                    onClick={() => setInput("Summarize the uploaded document")}
                    className="px-4 py-3 border border-gray-200 rounded-xl hover:bg-gray-100 hover:shadow-md hover:scale-[1.02] transition text-sm flex items-center justify-center gap-2 shadow-sm"
                  >
                    📄 Summarize document
                  </button>

                  <button
                    onClick={() => setInput("What are convolution layers?")}
                    className="px-4 py-3 border border-gray-200 rounded-xl hover:bg-gray-100 hover:shadow-md hover:scale-[1.02] transition text-sm flex items-center justify-center gap-2 shadow-sm"
                  >
                    🧠 Explain concept
                  </button>

                </div>
              </div>
            </div>
          )}

          {/* 🔥 MESSAGES */}
          {messages.map((msg, i) => (
            <ChatMessage key={i} msg={msg} />
          ))}

        </div>
      </div>

      {/* 🔥 INPUT BAR */}
      <div className="p-4 bg-white border-t shadow-md flex items-center">

        <div className="max-w-4xl mx-auto w-full flex gap-3">
          <input
            className="flex-1 px-5 py-3 border border-gray-300 rounded-full shadow-md focus:outline-none focus:ring-2 focus:ring-blue-400 focus:border-transparent transition"
            placeholder="Ask something..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && handleSend()}
          />

          <button
            onClick={handleSend}
            disabled={loading}
            className="px-6 py-3 bg-blue-600 text-white rounded-full hover:bg-blue-700 hover:shadow-lg active:scale-[0.98] transition"
          >
            Send
          </button>
        </div>

      </div>
    </div>
  );
}