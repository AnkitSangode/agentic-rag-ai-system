export default function MessageBubble({ message }) {
  const isUser = message.role === "user";

  return (
    <div className={`p-2 my-2 ${isUser ? "text-right" : "text-left"}`}>
      <div
        className={`inline-block p-3 rounded ${
          isUser ? "bg-blue-500 text-white" : "bg-gray-200"
        }`}
      >
        {message.content}
      </div>
    </div>
  );
}