import "./globals.css";

export const metadata = {
  title: "Translator + Corrector",
  description: "Educational chatbot with LangGraph agent orchestration",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body className="min-h-screen">{children}</body>
    </html>
  );
}
