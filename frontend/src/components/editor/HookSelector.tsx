"use client";

import React, { useState } from "react";
import { Sparkles, Check, ArrowRight, Zap, Target } from "lucide-react";
import { HookVariation } from "@/types";

interface HookSelectorProps {
  originalHook: string;
  hookVariations: HookVariation[];
  selectedHookIndex: number;
  onSelectHook: (index: number) => void;
}

export function HookSelector({
  originalHook,
  hookVariations,
  selectedHookIndex,
  onSelectHook,
}: HookSelectorProps) {
  return (
    <div className="space-y-6">
      {/* Original Hook vs AI Rewrite explanation */}
      <div className="glass-panel p-5 rounded-2xl border border-purple-500/20 bg-gradient-to-r from-purple-950/20 via-slate-900 to-indigo-950/20 space-y-3">
        <div className="flex items-center gap-2">
          <Sparkles className="w-4 h-4 text-purple-400" />
          <h4 className="text-sm font-bold text-white">Hook Improvement AI (First 3 Seconds)</h4>
        </div>
        <p className="text-xs text-slate-300 leading-relaxed">
          Over 65% of short-form viewers swipe away within the first 3 seconds. The Hook AI rewrites your opening using proven viral retention psychology to maximize initial watch time.
        </p>

        {/* Original Hook Display */}
        <div className="p-3.5 rounded-xl bg-slate-950/60 border border-white/5 flex items-start gap-3">
          <span className="text-[10px] uppercase font-bold tracking-wider px-2 py-0.5 rounded bg-slate-800 text-slate-400 mt-0.5">
            Original
          </span>
          <p className="text-xs text-slate-300 font-medium italic">
            &ldquo;{originalHook || "Today I am going to explain how our business works..."}&rdquo;
          </p>
        </div>
      </div>

      {/* 5 Alternative AI Rewrites */}
      <div className="space-y-3">
        <h5 className="text-xs font-bold text-slate-400 uppercase tracking-wider flex items-center justify-between">
          <span>5 Alternative High-Retention Hooks</span>
          <span className="text-emerald-400 font-mono font-normal">Click to apply to clip</span>
        </h5>

        <div className="space-y-2.5">
          {hookVariations.map((v, idx) => {
            const isSelected = selectedHookIndex === idx;
            return (
              <div
                key={idx}
                onClick={() => onSelectHook(idx)}
                className={`p-4 rounded-xl border transition cursor-pointer flex items-center justify-between gap-4 ${
                  isSelected
                    ? "bg-slate-900 border-purple-500 shadow-md shadow-purple-500/10"
                    : "glass-panel border-white/5 hover:border-white/20"
                }`}
              >
                <div className="space-y-1.5 flex-1">
                  <div className="flex items-center gap-2">
                    <span className="text-[10px] font-bold px-2 py-0.5 rounded bg-purple-500/10 text-purple-300 border border-purple-500/20">
                      {v.psychological_angle}
                    </span>
                    <span className="text-[10px] font-mono text-emerald-400 font-semibold flex items-center gap-1">
                      <Zap className="w-3 h-3" />
                      {v.predicted_retention_boost}
                    </span>
                  </div>
                  <p className="text-xs font-medium text-white leading-relaxed">
                    &ldquo;{v.text}&rdquo;
                  </p>
                </div>

                <div
                  className={`w-6 h-6 rounded-full flex items-center justify-center transition ${
                    isSelected ? "bg-purple-500 text-white" : "border border-white/20 text-transparent"
                  }`}
                >
                  <Check className="w-3.5 h-3.5" />
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
