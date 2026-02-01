import type { Metadata } from "next";
import { Inter, JetBrains_Mono } from "next/font/google";
import "./globals.css";

const inter = Inter({
  variable: "--font-geist-sans",
  subsets: ["latin"],
  display: "swap",
});

const jetbrainsMono = JetBrains_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
  display: "swap",
});

export const metadata: Metadata = {
  title: "SummarizeAI | Intelligent Text Summarization",
  description: "Transform lengthy articles into concise summaries using our advanced AI-powered text summarization model. Built with Seq2Seq architecture and Attention mechanism.",
  keywords: ["text summarization", "AI", "NLP", "machine learning", "summarizer", "deep learning"],
  authors: [{ name: "SummarizeAI Team" }],
  openGraph: {
    title: "SummarizeAI | Intelligent Text Summarization",
    description: "Transform lengthy articles into concise summaries using advanced AI",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body
        className={`${inter.variable} ${jetbrainsMono.variable} antialiased`}
      >
        {/* Animated Background */}
        <div className="animated-bg" />

        {/* Floating Orbs */}
        <div className="orb orb-1" />
        <div className="orb orb-2" />
        <div className="orb orb-3" />

        {children}
      </body>
    </html>
  );
}
