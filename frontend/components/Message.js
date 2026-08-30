export default function Message({ label, content }) {
  if (!content) return null;

  return (
    <div>
      <h3 className="text-sm font-semibold text-gray-600 mb-1">{label}</h3>
      <p className="text-gray-900 whitespace-pre-wrap">{content}</p>
    </div>
  );
}
