const LANGUAGES = [
  "Spanish",
  "English",
  "French",
  "Portuguese",
  "Italian",
  "German",
];

export default function LanguageSelector({ value, onChange, disabled }) {
  return (
    <div>
      <label htmlFor="target-language" className="block text-sm font-medium text-gray-700 mb-1">
        Target language
      </label>
      <select
        id="target-language"
        value={value}
        onChange={(e) => onChange(e.target.value)}
        disabled={disabled}
        className="w-full rounded-md border border-gray-300 bg-white px-3 py-2 text-sm shadow-sm focus:border-blue-500 focus:outline-none focus:ring-1 focus:ring-blue-500 disabled:opacity-50"
      >
        {LANGUAGES.map((lang) => (
          <option key={lang} value={lang}>
            {lang}
          </option>
        ))}
      </select>
    </div>
  );
}
