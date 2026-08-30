const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export async function translateText(text, targetLanguage) {
  const response = await fetch(`${API_URL}/api/translate`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      text,
      target_language: targetLanguage,
    }),
  });

  if (!response.ok) {
    let message = "Unable to translate the text. Please try again.";
    try {
      const errorData = await response.json();
      if (errorData.detail) {
        message = errorData.detail;
      }
    } catch {
      // Use default message if response body is not JSON.
    }
    throw new Error(message);
  }

  return response.json();
}
