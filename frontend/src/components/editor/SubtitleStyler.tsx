"use client";

import React from "react";
import { Sparkles, Globe, Smile, Type, Check } from "lucide-react";
import { SUBTITLE_PRESETS } from "@/lib/presets";
import { SubtitleWord } from "@/types";

interface SubtitleStylerProps {
  currentStyle: string;
  onStyleChange: (styleId: string) => void;
  language: string;
  onLanguageChange: (lang: string) => void;
  words: SubtitleWord[];
  emojisEnabled: boolean;
  onToggleEmojis: () => void;
}

const LANGUAGES = [
  { code: "en", name: "English" },
  { code: "hi", name: "Hindi (हिंदी)" },
  { code: "mr", name: "Marathi (मराठी)" },
  { code: "es", name: "Spanish (Español)" },
  { code: "fr", name: "French (Français)" },
  { code: "de", name: "German (Deutsch)" },
  { code: "ar", name: "Arabic (العربية)" },
  { code: "ja", name: "Japanese (日本語)" },
];

export function SubtitleStyler({
  currentStyle,
  onStyleChange,
  language,
  onLanguageChange,
  words,
  emojisEnabled,
  onToggleEmojis,
}: SubtitleStylerProps) {
  return (
    <div className="space-y-6">
      {/* 5 Viral Subtitle Presets */}
      <div>
        <h4 className="text-sm font-bold text-white mb-3 flex items-center gap-2">
          <Type className="w-4 h-4 text-emerald-400" />
          <span>Viral Subtitle Style Presets</span>
        </h4>

        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3">
          {Object.values(SUBTITLE_PRESETS).map((p) => {
            const isSelected = currentStyle === p.id;
            return (
              <button
                key={p.id}
                onClick={() => onStyleChange(p.id)}
                className={`p-4 rounded-xl text-left border transition relative overflow-hidden flex flex-col justify-between ${
                  isSelected
                    ? "bg-slate-900 border-emerald-500 shadow-md shadow-emerald-500/10"
                    : "glass-panel border-white/5 hover:border-white/20"
                }`}
              >
                {isSelected && (
                  <div className="absolute top-2 right-2 w-5 h-5 rounded-full bg-emerald-500 text-black flex items-center justify-center">
                    <Check className="w-3 h-3 stroke-[3]" />
                  </div>
                )}
                <div>
                  <span className="text-xs font-semibold text-slate-300 block">{p.name}</span>
                  <div className="mt-3 p-2.5 rounded bg-black/60 flex items-center justify-center">
                    <span
                      style={{
                        color: p.highlight_color,
                        fontFamily: p.fontname,
                        textTransform: p.uppercase ? "uppercase" : "none",
                        fontWeight: "900",
                        letterSpacing: "0.05em"
                      }}
                      className="text-sm font-black drop-shadow"
                    >
                      SAMPLE TEXT 🔥
                    </span>
                  </div>
                </div>

                <div className="mt-3 flex items-center gap-2 text-[10px] text-slate-400 font-mono">
                  <span>{p.words_per_frame} words/frame</span>
                  <span>•</span>
                  <span>{p.uppercase ? "ALL CAPS" : "Standard"}</span>
                </div>
              </button>
            );
          })}
        </div>
      </div>

      {/* Language & Emoji Controls */}
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        {/* Language Selection */}
        <div className="glass-panel p-4 rounded-xl border border-white/5 space-y-2">
          <label className="text-xs font-bold text-slate-300 flex items-center gap-1.5">
            <Globe className="w-3.5 h-3.5 text-blue-400" />
            <span>Spoken & Subtitle Language</span>
          </label>
          <select
            value={language}
            onChange={(e) => onLanguageChange(e.target.value)}
            className="w-full bg-slate-900 border border-white/10 rounded-lg px-3 py-2 text-xs text-white focus:outline-none focus:border-emerald-500"
          >
            {LANGUAGES.map((l) => (
              <option key={l.code} value={l.code}>
                {l.name}
              </option>
            ))}
          </select>
          <p className="text-[10px] text-slate-500">
            Translates subtitles natively while retaining karaoke timestamps.
          </p>
        </div>

        {/* Emojis & Word Highlighting */}
        <div className="glass-panel p-4 rounded-xl border border-white/5 flex items-center justify-between">
          <div>
            <label className="text-xs font-bold text-slate-300 flex items-center gap-1.5">
              <Smile className="w-3.5 h-3.5 text-amber-400" />
              <span>Smart Emojis & Bounce Effects</span>
            </label>
            <p className="text-[10px] text-slate-400 mt-1 max-w-xs">
              Automatically inserts contextual emojis on trigger words (💰, 🔥, 💀, 🤫).
            </p>
          </div>
          <button
            onClick={onToggleEmojis}
            className={`w-12 h-6 rounded-full transition-colors relative ${
              emojisEnabled ? "bg-emerald-500" : "bg-slate-700"
            }`}
          >
            <div
              className={`w-4 h-4 rounded-full bg-white transition-transform absolute top-1 ${
                emojisEnabled ? "left-7" : "left-1"
              }`}
            />
          </button>
        </div>
      </div>

      {/* Word-by-Word Timeline Inspector */}
      <div className="glass-panel p-4 rounded-xl border border-white/5 space-y-3">
        <h5 className="text-xs font-bold text-slate-300 flex items-center justify-between">
          <span>Word-by-Word Timing Transcript ({words.length} words)</span>
          <span className="text-[10px] font-mono text-emerald-400">Whisper Large-v3 Word Timestamps</span>
        </h5>

        <div className="max-h-48 overflow-y-auto space-y-1.5 pr-2">
          {words.map((w, idx) => (
            <div
              key={idx}
              className="flex items-center justify-between px-3 py-1.5 rounded-lg bg-slate-900/50 border border-white/5 text-xs hover:border-emerald-500/30 transition"
            >
              <div className="flex items-center gap-2">
                <span className="font-mono text-slate-500 text-[10px] w-6">{idx + 1}</span>
                <span className={`font-semibold ${w.is_keyword ? "text-emerald-400" : "text-white"}`}>
                  {w.word}
                </span>
                {w.emoji && <span className="text-xs">{w.emoji}</span>}
              </div>
              <span className="text-[10px] font-mono text-slate-400">
                {w.start.toFixed(2)}s - {w.end.toFixed(2)}s
              </span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
