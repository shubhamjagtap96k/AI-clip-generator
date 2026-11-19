"use client";

import React, { useState, useEffect } from "react";
import { useParams, useRouter } from "next/navigation";
import Link from "next/link";
import {
  ArrowLeft,
  Sparkles,
  Flame,
  Type,
  Film,
  Hash,
  Download,
  Share2,
  Clock,
  Layers,
  Sliders,
  CheckCircle2
} from "lucide-react";

import { VideoPlayer916 } from "@/components/editor/VideoPlayer916";
import { ViralScoreBreakdown } from "@/components/editor/ViralScoreBreakdown";
import { SubtitleStyler } from "@/components/editor/SubtitleStyler";
import { HookSelector } from "@/components/editor/HookSelector";
import { BRollTimeline } from "@/components/editor/BRollTimeline";
import { ContentOptimizerView } from "@/components/editor/ContentOptimizerView";
import { ExportModal } from "@/components/editor/ExportModal";

import { fetchClipById } from "@/lib/api";
import { Clip } from "@/types";

export default function ClipEditorPage() {
  const params = useParams();
  const router = useRouter();
  const clipId = (params?.clipId as string) || "clip-001";

  const [clip, setClip] = useState<Clip | null>(null);
  const [activeTab, setActiveTab] = useState<"viral" | "subtitles" | "hooks" | "broll" | "optimization">("viral");
  const [activeStyle, setActiveStyle] = useState<string>("hormozi");
  const [language, setLanguage] = useState<string>("en");
  const [emojisEnabled, setEmojisEnabled] = useState<boolean>(true);
  const [selectedHookIndex, setSelectedHookIndex] = useState<number>(0);
  const [isExportOpen, setIsExportOpen] = useState<boolean>(false);

  useEffect(() => {
    fetchClipById(clipId).then((data) => {
      setClip(data);
      if (data.subtitle_style) setActiveStyle(data.subtitle_style);
      if (data.subtitle_language) setLanguage(data.subtitle_language);
    });
  }, [clipId]);

  if (!clip) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="flex items-center gap-3 text-emerald-400 font-mono text-sm">
          <div className="w-5 h-5 border-2 border-emerald-400 border-t-transparent rounded-full animate-spin" />
          <span>Loading Short Studio Editor...</span>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-[#090A0F] flex flex-col pb-12">
      {/* Top Action Bar */}
      <div className="border-b border-white/10 glass-panel px-4 sm:px-8 py-3.5 flex items-center justify-between sticky top-16 z-40 bg-[#090A0F]/90 backdrop-blur-md">
        <div className="flex items-center gap-3">
          <Link
            href="/dashboard"
            className="p-2 rounded-lg bg-slate-900 border border-white/5 text-slate-400 hover:text-white transition"
          >
            <ArrowLeft className="w-4 h-4" />
          </Link>
          <div>
            <div className="flex items-center gap-2">
              <h2 className="text-sm font-bold text-white">Viral Clip #{clip.id}</h2>
              <span className="px-2 py-0.5 rounded-full text-[10px] font-mono font-bold bg-emerald-500/10 text-emerald-400 border border-emerald-500/30 flex items-center gap-1">
                <Flame className="w-3 h-3" />
                Score: {clip.viral_score.toFixed(1)}/100
              </span>
            </div>
            <p className="text-[11px] text-slate-400">
              Duration: {clip.duration.toFixed(1)}s • 9:16 Vertical Reframed
            </p>
          </div>
        </div>

        <div className="flex items-center gap-2">
          <button
            onClick={() => setIsExportOpen(true)}
            className="flex items-center gap-2 px-4 py-2 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-black font-bold text-xs shadow-lg shadow-emerald-500/20 transition active:scale-95"
          >
            <Download className="w-3.5 h-3.5" />
            <span>Export 1080p Short</span>
          </button>
        </div>
      </div>

      {/* Main Studio Grid */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-6 w-full grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        
        {/* Left Column: 9:16 Video Canvas Preview */}
        <div className="lg:col-span-5 sticky top-36">
          <div className="glass-panel p-4 rounded-3xl border border-white/10 flex flex-col items-center">
            <VideoPlayer916
              clip={clip}
              activeStyle={activeStyle}
              showBRoll={true}
            />
          </div>
        </div>

        {/* Right Column: Tabbed Control Center */}
        <div className="lg:col-span-7 space-y-6">
          
          {/* Navigation Tabs */}
          <div className="flex items-center gap-2 border-b border-white/10 pb-3 overflow-x-auto">
            <button
              onClick={() => setActiveTab("viral")}
              className={`flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-bold transition whitespace-nowrap ${
                activeTab === "viral"
                  ? "bg-emerald-500 text-black shadow-md shadow-emerald-500/20"
                  : "text-slate-400 hover:text-white hover:bg-slate-900"
              }`}
            >
              <Flame className="w-3.5 h-3.5" />
              <span>Viral Score & Timestamps</span>
            </button>

            <button
              onClick={() => setActiveTab("subtitles")}
              className={`flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-bold transition whitespace-nowrap ${
                activeTab === "subtitles"
                  ? "bg-emerald-500 text-black shadow-md shadow-emerald-500/20"
                  : "text-slate-400 hover:text-white hover:bg-slate-900"
              }`}
            >
              <Type className="w-3.5 h-3.5" />
              <span>Animated Subtitles</span>
            </button>

            <button
              onClick={() => setActiveTab("hooks")}
              className={`flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-bold transition whitespace-nowrap ${
                activeTab === "hooks"
                  ? "bg-emerald-500 text-black shadow-md shadow-emerald-500/20"
                  : "text-slate-400 hover:text-white hover:bg-slate-900"
              }`}
            >
              <Sparkles className="w-3.5 h-3.5" />
              <span>Hook Improvement AI</span>
            </button>

            <button
              onClick={() => setActiveTab("broll")}
              className={`flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-bold transition whitespace-nowrap ${
                activeTab === "broll"
                  ? "bg-emerald-500 text-black shadow-md shadow-emerald-500/20"
                  : "text-slate-400 hover:text-white hover:bg-slate-900"
              }`}
            >
              <Film className="w-3.5 h-3.5" />
              <span>Auto B-Roll</span>
            </button>

            <button
              onClick={() => setActiveTab("optimization")}
              className={`flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-bold transition whitespace-nowrap ${
                activeTab === "optimization"
                  ? "bg-emerald-500 text-black shadow-md shadow-emerald-500/20"
                  : "text-slate-400 hover:text-white hover:bg-slate-900"
              }`}
            >
              <Hash className="w-3.5 h-3.5" />
              <span>10x SEO Metadata</span>
            </button>
          </div>

          {/* Tab Views */}
          <div className="transition-all">
            {activeTab === "viral" && (
              <ViralScoreBreakdown
                score={clip.viral_score}
                breakdown={clip.score_breakdown}
                timestamps={clip.narrative_timestamps}
                viralReasoning={clip.viral_reasoning}
                keyLesson={clip.key_lesson}
                emotionalStatement={clip.emotional_statement}
                surprisingFact={clip.surprising_fact}
              />
            )}

            {activeTab === "subtitles" && (
              <SubtitleStyler
                currentStyle={activeStyle}
                onStyleChange={(s) => setActiveStyle(s)}
                language={language}
                onLanguageChange={(l) => setLanguage(l)}
                words={clip.subtitle_words || []}
                emojisEnabled={emojisEnabled}
                onToggleEmojis={() => setEmojisEnabled(!emojisEnabled)}
              />
            )}

            {activeTab === "hooks" && (
              <HookSelector
                originalHook={clip.original_hook || ""}
                hookVariations={clip.hook_variations || []}
                selectedHookIndex={selectedHookIndex}
                onSelectHook={(idx) => setSelectedHookIndex(idx)}
              />
            )}

            {activeTab === "broll" && (
              <BRollTimeline cues={clip.b_roll_cues || []} />
            )}

            {activeTab === "optimization" && (
              <ContentOptimizerView variants={clip.content_optimizations || []} />
            )}
          </div>

        </div>

      </div>

      {/* Export Modal */}
      <ExportModal
        clipId={clip.id}
        isOpen={isExportOpen}
        onClose={() => setIsExportOpen(false)}
      />
    </div>
  );
}
