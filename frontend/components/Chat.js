export default function Chat({ text, onTextChange, onSubmit, loading, targetLanguage, onLanguageChange }) {
  return (
    <div className="space-y-4">
      <div>
        <label htmlFor="input-text" className="block text-sm font-medium text-gray-700 mb-1">
          Text
        </label>
        <textarea
          id="input-text"
          value={text}
          onChange={(e) => onTextChange(e.target.value)}
          disabled={loading}
          rows={4}
          placeholder="Enter text to translate..."
          className="w-full rounded-md border border-gray-300 px-3 py-2 text-sm shadow-sm focus:border-blue-500 focus:outline-none focus:ring-1 focus:ring-blue-500 disabled:opacity-50 resize-y"
        />
      </div>

      <button
        type="button"
        onClick={onSubmit}
        disabled={loading || !text.trim()}
        className="w-full rounded-md bg-blue-600 px-4 py-2 text-sm font-medium text-white shadow-sm hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed"
      >
        {loading ? "Translating..." : "Translate"}
      </button>
    </div>
  );
}
