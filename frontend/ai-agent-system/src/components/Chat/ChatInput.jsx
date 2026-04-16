import { useState } from "react";

export default function ChatInput({ onSend, loading }) {
  const [input, setInput] = useState("");

  const handleSend = () => {
    if (!input.trim()) return;

    onSend(input);
    setInput("");
  };

  return (
    <div className="flex gap-2">
      <input
        className="flex-1 border p-2"
        value={input}
        onChange={(e) => setInput(e.target.value)}
      />
      <button onClick={handleSend} disabled={loading}>
        Send
      </button>
    </div>
  );
}