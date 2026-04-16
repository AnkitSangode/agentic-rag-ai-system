export default function ChatMessage({ msg }) {
  const isUser = msg.role === "user";

  return (
    <div className={`flex w-full ${isUser ? "justify-end" : "justify-start"}`}>
      
      <div
        className={`
          px-4 py-3 rounded-2xl shadow-sm text-sm whitespace-pre-wrap
          max-w-[70%] leading-relaxed
          ${isUser
            ? "bg-blue-500 text-white rounded-br-sm"
            : "bg-white text-gray-800 border border-gray-200 rounded-bl-sm"}
        `}
      >
        <p>{msg.content}</p>

        {!isUser && <span className="animate-pulse ml-1">▌</span>}

        {!isUser && msg.sources?.length > 0 && (
          <details className="mt-3 text-xs text-gray-500">
            <summary className="cursor-pointer font-medium">
              📄 Sources
            </summary>

            <div className="mt-2 space-y-2">
              {msg.sources.map((s, i) => (
                <div key={i} className="p-2 border border-gray-200 rounded bg-gray-50">
                  <p className="font-medium">{s.filename}</p>
                  <p>Chunk: {s.chunk_index}</p>
                </div>
              ))}
            </div>
          </details>
        )}
      </div>
    </div>
  );
}