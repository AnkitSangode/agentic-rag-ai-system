import UploadPanel from "../upload/UploadPanel"
import { useChat } from "../../hooks/useChat";
import ChatInput from "./ChatInput";
import MessageBubble from "./MessageBubble";

export default function ChatWindow() {
  const { messages, send, loading } = useChat();

  return (
    <div className="flex flex-col h-screen">

      {/* 🔥 Upload Panel */}
      <UploadPanel />

      {/* Chat Area */}
      <div className="flex-1 overflow-y-auto p-4">
        {messages.map((msg, i) => (
          <MessageBubble key={i} message={msg} />
        ))}
      </div>

      <ChatInput onSend={send} loading={loading} />
    </div>
  );
}