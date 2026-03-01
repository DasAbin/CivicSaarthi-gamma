export default function SourceCard({ source }) {
  if (!source) return null;

  return (
    <div className="border rounded p-2 bg-gray-50 text-sm text-gray-700">
      <p className="font-semibold">Source: {source.filename}</p>
      <p className="text-xs mt-1">
        {(source.text || "").substring(0, 200)}...
      </p>
    </div>
  );
}

