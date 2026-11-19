"use client";

import React from "react";
import Link from "next/link";
import { Flame, Play, Clock, Sparkles, Download, ArrowUpRight } from "lucide-react";
import { Clip } from "@/types";

interface ClipCardProps {
  clip: Clip;
  onQuickExport?: (clipId: string) => void;
}

export function ClipCard({ clip, onQuickExport }: ClipCardProps) {
  const isTopTier = clip.viral_score >= 90;

  return (
    <div className="glass-panel rounded-2xl overflow-hidden border border-white/5 hover:border-emerald-500/40 transition duration-300 flex flex-col justify-between group">
      <div>
        {/* Thumbnail & Aspect Mockup */}
        <div className="relative aspect-[9/14] bg-slate-950 overflow-hidden">
          <img
            src={clip.thumbnail_url || "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=800&auto=format&fit=crop&q=60"}
            alt="Short Preview"
            className="w-full h-full object-cover group-hover:scale-105 transition duration-500 opacity-90"
          />

          {/* Top Score Badge */}
          <div className="absolute top-3 left-3 z-10 flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-black/80 backdrop-blur-md border border-white/10">
            <Flame className={`w-3.5 h-3.5 ${isTopTier ? "text-rose-400 animate-pulse" : "text-emerald-400"}`} />
            <span className="text-xs font-black font-mono text-white">
              {clip.viral_score.toFixed(1)}
            </span>
            <span className="text-[10px] text-slate-400 font-mono">/100</span>
          </div>

          {/* Duration Badge */}
          <div className="absolute top-3 right-3 z-10 px-2 py-0.5 rounded-md bg-black/70 backdrop-blur-md text-[10px] font-mono text-slate-300 border border-white/10">
            {clip.duration.toFixed(1)}s
          </div>

          {/* Subtitle Style Badge */}
          <div className="absolute bottom-3 left-3 z-10 px-2 py-0.5 rounded-md bg-emerald-500/20 backdrop-blur-md text-[10px] font-bold text-emerald-400 border border-emerald-500/30 uppercase tracking-wider">
            {clip.subtitle_style} style
          </div>

          {/* Center Play Button Overlay */}
          <Link
            href={`/editor/${clip.id}`}
            className="absolute inset-0 z-20 flex items-center justify-center bg-black/40 opacity-0 group-hover:opacity-100 transition backdrop-blur-[2px]"
          >
            <div className="w-12 h-12 rounded-full bg-emerald-500 text-black flex items-center justify-center shadow-lg shadow-emerald-500/40 transform scale-75 group-hover:scale-100 transition">
              <Play className="w-5 h-5 fill-current ml-0.5" />
            </div>
          </Link>
        </div>

        {/* Content Info */}
        <div className="p-4 space-y-2">
          <div className="flex items-center gap-2 text-[10px] font-mono text-slate-400">
            <span>Hook: {clip.narrative_timestamps.hook.start.toFixed(1)}s - {clip.narrative_timestamps.hook.end.toFixed(1)}s</span>
            <span>•</span>
            <span className="text-emerald-400">9:16 Auto Reframe</span>
          </div>

          <p className="text-xs font-semibold text-white line-clamp-2 leading-relaxed">
            {clip.key_lesson || clip.viral_reasoning || "High viral retention segment detected."}
          </p>
        </div>
      </div>

      {/* Card Footer Actions */}
      <div className="p-4 pt-0 flex items-center gap-2">
        <Link
          href={`/editor/${clip.id}`}
          className="flex-1 py-2 rounded-xl bg-slate-900 hover:bg-slate-800 border border-white/10 text-white text-xs font-bold flex items-center justify-center gap-1.5 transition"
        >
          <span>Open Studio</span>
          <ArrowUpRight className="w-3.5 h-3.5 text-emerald-400" />
        </Link>

        {onQuickExport && (
          <button
            onClick={() => onQuickExport(clip.id)}
            className="p-2 rounded-xl bg-emerald-500/10 hover:bg-emerald-500/20 text-emerald-400 border border-emerald-500/20 transition"
            title="Quick 1080p Export"
          >
            <Download className="w-4 h-4" />
          </button>
        )}
      </div>
    </div>
  );
}
