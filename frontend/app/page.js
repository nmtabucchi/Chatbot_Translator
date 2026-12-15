"use client";

import { useState } from "react";
import Chat from "../components/Chat";
import LanguageSelector from "../components/LanguageSelector";
import TranslationResult from "../components/TranslationResult";
import { translateText } from "../services/translationApi";

export default function HomePage() {
  const [text, setText] = useState("");
  const [targetLanguage, setTargetLanguage] = useState("Spanish");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  async function handleTranslate() {
    if (!text.trim() || loading) return;

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const data = await translateText(text.trim(), targetLanguage);
      setResult(data);
    } catch (err) {
      setError(err.message || "Unable to translate the text. Please try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen flex items-start justify-center py-12 px-4 background_color">
      <div className="w-full max-w-2xl bg-white rounded-lg shadow-md p-8">
        <h1 className="text-2xl font-bold text-center text-gray-900 mb-8">
          Translator + Corrector
        </h1>

        <div className="space-y-4">
          <Chat
            text={text}
            onTextChange={setText}
            onSubmit={handleTranslate}
            loading={loading}
            targetLanguage={targetLanguage}
            onLanguageChange={setTargetLanguage}
          />

          <LanguageSelector
            value={targetLanguage}
            onChange={setTargetLanguage}
            disabled={loading}
          />
        </div>

        {error && (
          <div className="mt-6 rounded-md bg-red-50 border border-red-200 px-4 py-3 text-sm text-red-700">
            {error}
          </div>
        )}

        {result && (
          <div className="mt-6">
            <TranslationResult result={result} />
          </div>
        )}
      </div>
    </main>
  );
}
