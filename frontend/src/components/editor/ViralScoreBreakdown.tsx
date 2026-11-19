"use client";

import React from "react";
import { Flame, Clock, Brain, AlertCircle, Sparkles, TrendingUp, BookOpen, Smile, Zap } from "lucide-react";
import { ViralScoreBreakdown as BreakdownType, NarrativeTimestamps } from "@/types";

interface ViralScoreBreakdownProps {
  score: number;
  breakdown: BreakdownType;
  timestamps: NarrativeTimestamps;
  viralReasoning?: string;
  keyLesson?: string;
  emotionalStatement?: string;
  surprisingFact?: string;
}

export function ViralScoreBreakdown({
  score,
  breakdown,
  timestamps,
  viralReasoning,
  keyLesson,
  emotionalStatement,
  surprisingFact,
}: ViralScoreBreakdownProps) {
  const metrics = [
    { label: "Audience Retention Prediction", weight: "30%", val: breakdown.retention_prediction, icon: TrendingUp, color: "from-emerald-400 to-teal-500" },
    { label: "Curiosity Gap", weight: "15%", val: breakdown.curiosity_gap, icon: Brain, color: "from-purple-400 to-indigo-500" },
    { label: "Emotional Intensity", weight: "15%", val: breakdown.emotional_intensity, icon: Flame, color: "from-rose-400 to-red-500" },
    { label: "Surprise Factor", weight: "10%", val: breakdown.surprise_factor, icon: Sparkles, color: "from-amber-400 to-yellow-500" },
    { label: "Visual Activity", weight: "10%", val: breakdown.visual_activity, icon: Zap, color: "from-blue-400 to-cyan-500" },
    { label: "Storytelling Score", weight: "10%", val: breakdown.storytelling, icon: BookOpen, color: "from-violet-400 to-purple-500" },
    { label: "Educational Value", weight: "10%", val: breakdown.educational_value, icon: BookOpen, color: "from-emerald-400 to-green-500" },
  ];

  const formatSeconds = (s: number) => {
    const mins = Math.floor(s / 60);
    const secs = Math.floor(s % 60);
    return `${mins.toString().padStart(2, "0")}:${secs.toString().padStart(2, "0")}`;
  };

  return (
    <div className="space-y-6">
      {/* Top Banner: Score Gauge & Status */}
      <div className="glass-panel p-5 rounded-2xl flex flex-col sm:flex-row items-center justify-between gap-4 border border-emerald-500/20 bg-gradient-to-r from-emerald-950/20 via-slate-900 to-purple-950/20">
        <div className="flex items-center gap-4">
          <div className="relative w-20 h-20 rounded-2xl bg-gradient-to-tr from-emerald-500 via-teal-400 to-blue-500 p-[2px] shadow-lg shadow-emerald-500/20 flex items-center justify-center">
            <div className="w-full h-full bg-[#090A0F] rounded-[14px] flex flex-col items-center justify-center">
              <span className="text-2xl font-black text-transparent bg-clip-text bg-gradient-to-r from-emerald-400 to-teal-200">
                {score.toFixed(1)}
              </span>
              <span className="text-[10px] text-slate-400 font-mono">/ 100</span>
            </div>
          </div>
          <div>
            <div className="flex items-center gap-2">
              <span className="px-2.5 py-0.5 rounded-full text-xs font-bold uppercase tracking-wider bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">
                Viral Potential: Extreme (&gt;85)
              </span>
            </div>
            <p className="text-xs text-slate-300 mt-1 max-w-sm">
              Predicted to generate strong algorithmic distribution across YouTube Shorts & TikTok.
            </p>
          </div>
        </div>

        {/* Narrative Flow Timestamps */}
        <div className="flex items-center gap-2 text-xs font-mono">
          <div className="px-3 py-2 rounded-xl bg-slate-900 border border-white/5 text-center">
            <span className="text-slate-400 block text-[10px] uppercase font-sans">Hook</span>
            <span className="text-emerald-400 font-bold">
              {formatSeconds(timestamps.hook.start)}-{formatSeconds(timestamps.hook.end)}
            </span>
          </div>
          <span className="text-slate-600">→</span>
          <div className="px-3 py-2 rounded-xl bg-slate-900 border border-white/5 text-center">
            <span className="text-slate-400 block text-[10px] uppercase font-sans">Main Value</span>
            <span className="text-blue-400 font-bold">
              {formatSeconds(timestamps.main_value.start)}-{formatSeconds(timestamps.main_value.end)}
            </span>
          </div>
          <span className="text-slate-600">→</span>
          <div className="px-3 py-2 rounded-xl bg-slate-900 border border-white/5 text-center">
            <span className="text-slate-400 block text-[10px] uppercase font-sans">CTA</span>
            <span className="text-purple-400 font-bold">
              {formatSeconds(timestamps.cta.start)}-{formatSeconds(timestamps.cta.end)}
            </span>
          </div>
        </div>
      </div>

      {/* Weighted Signals Breakdown */}
      <div className="glass-panel p-5 rounded-2xl space-y-4">
        <h4 className="text-sm font-bold text-white flex items-center justify-between">
          <span>AI Multimodal Scoring Formula</span>
          <span className="text-xs font-mono text-slate-400">Target Threshold: &gt; 85/100</span>
        </h4>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
          {metrics.map((m, idx) => {
            const Icon = m.icon;
            return (
              <div key={idx} className="p-3 rounded-xl bg-slate-900/60 border border-white/5 space-y-2">
                <div className="flex items-center justify-between text-xs">
                  <div className="flex items-center gap-1.5 text-slate-300">
                    <Icon className="w-3.5 h-3.5 text-emerald-400" />
                    <span>{m.label}</span>
                    <span className="text-[10px] text-slate-500 font-mono">({m.weight})</span>
                  </div>
                  <span className="font-mono font-bold text-white">{m.val.toFixed(1)}</span>
                </div>
                {/* Progress Track */}
                <div className="w-full h-1.5 bg-slate-800 rounded-full overflow-hidden">
                  <div
                    className={`h-full bg-gradient-to-r ${m.color} rounded-full`}
                    style={{ width: `${m.val}%` }}
                  />
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* AI Narrative Insights */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs">
        {keyLesson && (
          <div className="p-4 rounded-xl glass-panel border border-blue-500/20 bg-blue-950/10 space-y-1">
            <span className="text-blue-400 font-semibold uppercase tracking-wider text-[10px] block">
              Core Lesson
            </span>
            <p className="text-slate-200">{keyLesson}</p>
          </div>
        )}
        {emotionalStatement && (
          <div className="p-4 rounded-xl glass-panel border border-rose-500/20 bg-rose-950/10 space-y-1">
            <span className="text-rose-400 font-semibold uppercase tracking-wider text-[10px] block">
              Emotional Peak
            </span>
            <p className="text-slate-200">{emotionalStatement}</p>
          </div>
        )}
        {surprisingFact && (
          <div className="p-4 rounded-xl glass-panel border border-amber-500/20 bg-amber-950/10 space-y-1">
            <span className="text-amber-400 font-semibold uppercase tracking-wider text-[10px] block">
              Surprising Fact
            </span>
            <p className="text-slate-200">{surprisingFact}</p>
          </div>
        )}
      </div>
    </div>
  );
}
