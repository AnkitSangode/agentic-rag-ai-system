import { useState } from "react";
import { sendMessage } from "../services/api";

export function useChat() {
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const send = async (query) => {
    setLoading(true);

    // user message
    setMessages((prev) => [
      ...prev,
      { role: "user", content: query },
      { role: "assistant", content: "" }
    ]);

    await sendMessage(query, (streamedText) => {
      setMessages((prev) => {
        const updated = [...prev];
        updated[updated.length - 1].content = streamedText;
        return updated;
      });
    });

    setLoading(false);
  };

  return { messages, send, loading };
}