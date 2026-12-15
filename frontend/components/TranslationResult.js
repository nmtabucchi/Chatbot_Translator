import Message from "./Message";

export default function TranslationResult({ result }) {
  if (!result) return null;

  const hasCorrections = result.corrections && result.corrections.length > 0;

  return (
    <div className="space-y-4 border-t border-gray-200 pt-6">
      <Message label="Original" content={result.original_text} />
      <Message label="Translation" content={result.translated_text} />
      <Message label="Correction" content={result.corrected_text} />

      <div className="box_result">
        <h3 className="text-sm font-semibold text-gray-600 mb-1">Corrections</h3>
        {hasCorrections ? (
          <ul className="space-y-2">
            {result.corrections.map((correction, index) => (
              <li key={index} className="text-sm text-gray-800 bg-yellow-50 rounded-md px-3 py-2">
                <span className="font-medium">{correction.original}</span>
                {" → "}
                <span className="font-medium">{correction.suggestion}</span>
                <span className="text-gray-500 block mt-0.5">{correction.reason}</span>
              </li>
            ))}
          </ul>
        ) : (
          <p className="text-gray-600 text-sm">No corrections were necessary.</p>
        )}
      </div>
    </div>
  );
}
