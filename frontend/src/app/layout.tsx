import type { Metadata } from "next";
import "./globals.css";
import { Navbar } from "../components/layout/Navbar";

export const metadata: Metadata = {
  title: "Shortify AI | Autonomous Long-to-Shorts AI Video Engine",
  description: "Automatically transform long YouTube videos into viral, high-retention 9:16 Shorts with Whisper Large-v3, Multimodal AI Scoring, Smart Reframing, and Animated Subtitles.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className="dark">
      <body className="min-h-screen bg-[#090A0F] text-slate-100 flex flex-col selection:bg-emerald-500 selection:text-black">
        <Navbar />
        <main className="flex-1">
          {children}
        </main>
      </body>
    </html>
  );
}
