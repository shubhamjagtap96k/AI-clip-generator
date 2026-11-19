"use client";

import React, { useState } from "react";
import { Copy, Check, Hash, Tag, Type, FileText, Sparkles } from "lucide-react";
import { ContentOptimizationVariant } from "@/types";

interface ContentOptimizerViewProps {
  variants: ContentOptimizationVariant[];
}

export function ContentOptimizerView({ variants }: ContentOptimizerViewProps) {
  const [selectedIdx, setSelectedIdx] = useState(0);
  const [copiedKey, setCopiedKey] = useState<string | null>(null);

  const activeVariant = variants[selectedIdx] || variants[0];

  const handleCopy = (text: string, key: string) => {
    navigator.clipboard.writeText(text);
    setCopiedKey(key);
    setTimeout(() => setCopiedKey(null), 2000);
  };

  return (
    <div className="space-y-6">
      {/* Top Banner */}
      <div className="glass-panel p-5 rounded-2xl border border-emerald-500/20 bg-gradient-to-r from-emerald-950/20 via-slate-900 to-teal-950/20 space-y-2">
        <div className="flex items-center gap-2">
          <Sparkles className="w-4 h-4 text-emerald-400" />
          <h4 className="text-sm font-bold text-white">AI Content Optimization (10 Viral Variants)</h4>
        </div>
        <p className="text-xs text-slate-300 leading-relaxed">
          Pre-generated, high CTR metadata packages engineered for YouTube Shorts, Instagram Reels, and TikTok algorithms. Choose from 10 distinct viral angles.
        </p>

        {/* 10 Variants Pills */}
        <div className="flex flex-wrap items-center gap-1.5 pt-2">
          {Array.from({ length: Math.max(10, variants.length) }).map((_, i) => (
            <button
              key={i}
              onClick={() => setSelectedIdx(i < variants.length ? i : 0)}
              className={`px-3 py-1 rounded-lg text-xs font-mono font-bold transition ${
                selectedIdx === i
                  ? "bg-emerald-500 text-black shadow-md shadow-emerald-500/20"
                  : "bg-slate-800 text-slate-400 hover:text-white hover:bg-slate-700"
              }`}
            >
              Variant #{i + 1}
            </button>
          ))}
        </div>
      </div>

      {/* Active Variant Breakdown */}
      {activeVariant && (
        <div className="space-y-4">
          {/* Shorts Title */}
          <div className="glass-panel p-4 rounded-xl border border-white/5 space-y-2">
            <div className="flex items-center justify-between text-xs font-bold text-slate-300">
              <span className="flex items-center gap-1.5 text-emerald-400">
                <Type className="w-3.5 h-3.5" />
                Shorts Title (High CTR)
              </span>
              <button
                onClick={() => handleCopy(activeVariant.shorts_title, "title")}
                className="flex items-center gap-1 text-[11px] text-slate-400 hover:text-white"
              >
                {copiedKey === "title" ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5" />}
                <span>{copiedKey === "title" ? "Copied" : "Copy"}</span>
              </button>
            </div>
            <p className="text-sm font-bold text-white bg-slate-950/60 p-3 rounded-lg border border-white/5">
              {activeVariant.shorts_title}
            </p>
          </div>

          {/* Thumbnail Text Hook */}
          <div className="glass-panel p-4 rounded-xl border border-white/5 space-y-2">
            <div className="flex items-center justify-between text-xs font-bold text-slate-300">
              <span className="flex items-center gap-1.5 text-amber-400">
                <Sparkles className="w-3.5 h-3.5" />
                Thumbnail Text Overlay (Shock Value)
              </span>
              <button
                onClick={() => handleCopy(activeVariant.thumbnail_text, "thumb")}
                className="flex items-center gap-1 text-[11px] text-slate-400 hover:text-white"
              >
                {copiedKey === "thumb" ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5" />}
                <span>{copiedKey === "thumb" ? "Copied" : "Copy"}</span>
              </button>
            </div>
            <div className="inline-block px-4 py-2 rounded-lg bg-amber-500/10 border border-amber-500/30 text-amber-400 font-black text-sm uppercase tracking-wider">
              {activeVariant.thumbnail_text}
            </div>
          </div>

          {/* Viral Hashtags & Keywords */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {/* Hashtags */}
            <div className="glass-panel p-4 rounded-xl border border-white/5 space-y-2">
              <div className="flex items-center justify-between text-xs font-bold text-slate-300">
                <span className="flex items-center gap-1.5 text-blue-400">
                  <Hash className="w-3.5 h-3.5" />
                  Viral Hashtags
                </span>
                <button
                  onClick={() => handleCopy(activeVariant.hashtags.join(" "), "tags")}
                  className="flex items-center gap-1 text-[11px] text-slate-400 hover:text-white"
                >
                  {copiedKey === "tags" ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5" />}
                  <span>{copiedKey === "tags" ? "Copied" : "Copy All"}</span>
                </button>
              </div>
              <div className="flex flex-wrap gap-1.5">
                {activeVariant.hashtags.map((h, i) => (
                  <span key={i} className="px-2 py-0.5 rounded bg-blue-500/10 text-blue-300 border border-blue-500/20 text-xs font-mono">
                    {h}
                  </span>
                ))}
              </div>
            </div>

            {/* Keywords */}
            <div className="glass-panel p-4 rounded-xl border border-white/5 space-y-2">
              <div className="flex items-center justify-between text-xs font-bold text-slate-300">
                <span className="flex items-center gap-1.5 text-purple-400">
                  <Tag className="w-3.5 h-3.5" />
                  SEO Keywords
                </span>
                <button
                  onClick={() => handleCopy(activeVariant.keywords.join(", "), "keys")}
                  className="flex items-center gap-1 text-[11px] text-slate-400 hover:text-white"
                >
                  {copiedKey === "keys" ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5" />}
                  <span>{copiedKey === "keys" ? "Copied" : "Copy All"}</span>
                </button>
              </div>
              <div className="flex flex-wrap gap-1.5">
                {activeVariant.keywords.map((k, i) => (
                  <span key={i} className="px-2 py-0.5 rounded bg-purple-500/10 text-purple-300 border border-purple-500/20 text-xs">
                    {k}
                  </span>
                ))}
              </div>
            </div>
          </div>

          {/* SEO Description */}
          <div className="glass-panel p-4 rounded-xl border border-white/5 space-y-2">
            <div className="flex items-center justify-between text-xs font-bold text-slate-300">
              <span className="flex items-center gap-1.5 text-slate-300">
                <FileText className="w-3.5 h-3.5 text-emerald-400" />
                Full SEO Description
              </span>
              <button
                onClick={() => handleCopy(activeVariant.seo_description, "desc")}
                className="flex items-center gap-1 text-[11px] text-slate-400 hover:text-white"
              >
                {copiedKey === "desc" ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5" />}
                <span>{copiedKey === "desc" ? "Copied" : "Copy"}</span>
              </button>
            </div>
            <pre className="text-xs text-slate-300 bg-slate-950/60 p-3 rounded-lg border border-white/5 whitespace-pre-wrap font-sans leading-relaxed">
              {activeVariant.seo_description}
            </pre>
          </div>
        </div>
      )}
    </div>
  );
}
