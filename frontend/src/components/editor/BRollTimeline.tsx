"use client";

import React from "react";
import { Film, Sparkles, Layers, Image as ImageIcon, CheckCircle2 } from "lucide-react";
import { BRollCue } from "@/types";

interface BRollTimelineProps {
  cues: BRollCue[];
  onToggleCue?: (index: number) => void;
}

export function BRollTimeline({ cues, onToggleCue }: BRollTimelineProps) {
  return (
    <div className="space-y-6">
      {/* Overview Banner */}
      <div className="glass-panel p-5 rounded-2xl border border-blue-500/20 bg-gradient-to-r from-blue-950/20 via-slate-900 to-indigo-950/20 space-y-2">
        <div className="flex items-center gap-2">
          <Film className="w-4 h-4 text-blue-400" />
          <h4 className="text-sm font-bold text-white">Automated B-Roll Insertion Engine</h4>
        </div>
        <p className="text-xs text-slate-300 leading-relaxed">
          When the speaker&apos;s face remains visually static for more than 3 seconds, Shortify AI automatically schedules high-energy cutaways, 3D graphics, motion backgrounds, and contextual icon overlays.
        </p>
      </div>

      {/* Cues List */}
      <div className="space-y-3">
        <h5 className="text-xs font-bold text-slate-400 uppercase tracking-wider flex items-center justify-between">
          <span>Scheduled B-Roll Cutaways ({cues.length})</span>
          <span className="text-blue-400 font-mono text-[10px]">Auto-Synced to Voice Cues</span>
        </h5>

        {cues.length === 0 ? (
          <div className="p-8 text-center glass-panel rounded-xl text-slate-400 text-xs">
            No static speech pauses detected. Clip has high natural visual momentum.
          </div>
        ) : (
          <div className="space-y-3">
            {cues.map((cue, idx) => (
              <div
                key={idx}
                className="p-4 rounded-xl glass-panel border border-white/5 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4"
              >
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 rounded-lg bg-blue-500/10 border border-blue-500/20 flex items-center justify-center text-blue-400">
                    <Sparkles className="w-5 h-5" />
                  </div>
                  <div>
                    <div className="flex items-center gap-2">
                      <span className="text-xs font-bold text-white">{cue.keyword}</span>
                      <span className="text-[10px] uppercase font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-300">
                        {cue.asset_type.replace("_", " ")}
                      </span>
                    </div>
                    <p className="text-[11px] text-slate-400 mt-0.5">
                      {cue.asset_title || "Kinetic 3D Graphic"}
                    </p>
                  </div>
                </div>

                <div className="flex items-center gap-3">
                  <div className="text-right">
                    <span className="text-xs font-mono font-bold text-emerald-400 block">
                      {cue.start_time.toFixed(1)}s - {cue.end_time.toFixed(1)}s
                    </span>
                    <span className="text-[10px] text-slate-500 font-mono">
                      {(cue.end_time - cue.start_time).toFixed(1)}s duration
                    </span>
                  </div>
                  <div className="p-1 rounded-full bg-emerald-500/20 text-emerald-400">
                    <CheckCircle2 className="w-4 h-4" />
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
