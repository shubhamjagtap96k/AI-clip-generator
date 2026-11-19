"use client";

import React, { useState, useEffect } from "react";
import Link from "next/link";
import {
  Sparkles,
  Youtube,
  Plus,
  Play,
  Flame,
  Layers,
  Filter,
  CheckCircle2,
  Clock,
  Download,
  Scissors,
  VolumeX,
  Volume2,
  Settings2,
  Loader2,
  ArrowUpRight
} from "lucide-react";

import { ClipCard } from "@/components/dashboard/ClipCard";
import { fetchVideos, fetchClips, submitYouTubeUrl } from "@/lib/api";
import { Video, Clip } from "@/types";

export default function DashboardPage() {
  const [urlInput, setUrlInput] = useState("");
  const [isBulkMode, setIsBulkMode] = useState(false);
  const [bulkUrls, setBulkUrls] = useState("");
  const [targetClipsCount, setTargetClipsCount] = useState(10);
  const [subtitleStyle, setSubtitleStyle] = useState("hormozi");
  const [skipSponsors, setSkipSponsors] = useState(true);
  const [removeSilence, setRemoveSilence] = useState(true);

  const [isSubmitting, setIsSubmitting] = useState(false);
  const [pipelineStep, setPipelineStep] = useState<string>("");
  const [pipelinePercent, setPipelinePercent] = useState<number>(0);
  const [justGeneratedId, setJustGeneratedId] = useState<string | null>(null);
  const [videos, setVideos] = useState<Video[]>([]);
  const [clips, setClips] = useState<Clip[]>([]);
  const [selectedVideoId, setSelectedVideoId] = useState<string>("vid-101");

  useEffect(() => {
    fetchVideos().then((vids) => {
      setVideos(vids);
      if (vids.length > 0) {
        setSelectedVideoId(vids[0].id);
        fetchClips(vids[0].id).then(setClips);
      }
    });
  }, []);

  const handleProcess = async (e: React.FormEvent) => {
    e.preventDefault();
    const url = (isBulkMode ? bulkUrls.split("\n")[0] : urlInput).trim();
    if (!url) return;

    setIsSubmitting(true);
    setJustGeneratedId(null);
    setPipelinePercent(15);
    setPipelineStep("Downloading high-definition streams & extracting 16kHz audio...");

    try {
      // Step simulation for instant visual feedback while AI generates
      await new Promise(r => setTimeout(r, 600));
      setPipelinePercent(40);
      setPipelineStep("Running Whisper Large-v3 word-level transcription & language detection...");

      await new Promise(r => setTimeout(r, 700));
      setPipelinePercent(65);
      setPipelineStep("Analyzing acoustic excitement, pitch (F0) & OpenCV face tracking...");

      await new Promise(r => setTimeout(r, 700));
      setPipelinePercent(85);
      setPipelineStep("Multimodal viral moment scoring & filtering clips > 85/100...");

      const newVideo = await submitYouTubeUrl(url, targetClipsCount, subtitleStyle);
      
      setPipelinePercent(100);
      setPipelineStep("Smart 9:16 Reframing & Animated Subtitles Generated!");
      await new Promise(r => setTimeout(r, 500));

      setVideos([newVideo, ...videos.filter(v => v.id !== newVideo.id)]);
      setUrlInput("");
      setBulkUrls("");
      setSelectedVideoId(newVideo.id);

      const generatedClips = await fetchClips(newVideo.id);
      setClips(generatedClips);

      if (generatedClips.length > 0) {
        setJustGeneratedId(generatedClips[0].id);
      }

      // Smooth scroll to results
      setTimeout(() => {
        document.getElementById("shorts-section")?.scrollIntoView({ behavior: "smooth" });
      }, 300);

    } catch (err) {
      console.error(err);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-10">
      
      {/* Welcome & Pipeline Header */}
      <div className="space-y-2">
        <div className="flex items-center gap-2">
          <span className="text-xs font-bold font-mono uppercase tracking-wider text-emerald-400 bg-emerald-500/10 px-2.5 py-1 rounded-full border border-emerald-500/20">
            Autonomous Shorts Engine
          </span>
        </div>
        <h1 className="text-2xl sm:text-3xl font-black text-white tracking-tight">
          Turn Any Long YouTube Video Into <span className="text-transparent bg-clip-text bg-gradient-to-r from-emerald-400 via-teal-300 to-blue-400">Viral 9:16 Shorts</span>
        </h1>
        <p className="text-xs sm:text-sm text-slate-400 max-w-2xl">
          Powered by Whisper Large-v3, Multimodal AI Scoring (retention, curiosity & emotions), Smart OpenCV Reframing, and Alex Hormozi animated subtitles.
        </p>
      </div>

      {/* Ingestion Console (Step 1 of User Flow) */}
      <div className="glass-panel p-6 rounded-3xl border border-white/10 space-y-5 bg-gradient-to-b from-[#12131C] to-[#0A0B10]">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-2 text-sm font-bold text-white">
            <Youtube className="w-5 h-5 text-red-500" />
            <span>Step 1: Enter YouTube Video URL</span>
          </div>

          <button
            type="button"
            onClick={() => setIsBulkMode(!isBulkMode)}
            className="text-xs font-semibold text-emerald-400 hover:text-emerald-300 transition"
          >
            {isBulkMode ? "← Single URL Mode" : "Bulk Batch Mode (up to 10 URLs)"}
          </button>
        </div>

        <form onSubmit={handleProcess} className="space-y-4">
          {!isBulkMode ? (
            <div className="flex flex-col sm:flex-row items-center gap-3">
              <div className="relative flex-1 w-full">
                <input
                  type="url"
                  required
                  value={urlInput}
                  onChange={(e) => setUrlInput(e.target.value)}
                  placeholder="https://www.youtube.com/watch?v=..."
                  className="w-full pl-11 pr-4 py-3.5 rounded-2xl bg-black/60 border border-white/10 text-white placeholder-slate-500 text-sm focus:outline-none focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 transition font-mono"
                />
                <Youtube className="w-5 h-5 text-slate-500 absolute left-4 top-4" />
              </div>

              <button
                type="submit"
                disabled={isSubmitting}
                className="w-full sm:w-auto px-6 py-3.5 rounded-2xl bg-emerald-500 hover:bg-emerald-400 text-black font-extrabold text-sm flex items-center justify-center gap-2 shadow-lg shadow-emerald-500/25 transition active:scale-95 disabled:opacity-50 whitespace-nowrap"
              >
                {isSubmitting ? (
                  <>
                    <Loader2 className="w-4 h-4 animate-spin" />
                    <span>Processing Whisper & AI...</span>
                  </>
                ) : (
                  <>
                    <Sparkles className="w-4 h-4" />
                    <span>Generate Viral Shorts</span>
                  </>
                )}
              </button>
            </div>
          ) : (
            <div className="space-y-3">
              <textarea
                rows={4}
                value={bulkUrls}
                onChange={(e) => setBulkUrls(e.target.value)}
                placeholder="Enter up to 10 YouTube URLs (one per line)&#10;https://www.youtube.com/watch?v=...&#10;https://www.youtube.com/watch?v=..."
                className="w-full p-4 rounded-2xl bg-black/60 border border-white/10 text-white placeholder-slate-500 text-sm focus:outline-none focus:border-emerald-500 transition font-mono"
              />
              <button
                type="button"
                onClick={handleProcess}
                disabled={isSubmitting}
                className="px-6 py-3.5 rounded-2xl bg-emerald-500 hover:bg-emerald-400 text-black font-extrabold text-sm flex items-center gap-2 shadow-lg shadow-emerald-500/25 transition active:scale-95"
              >
                <Sparkles className="w-4 h-4" />
                <span>Process All URLs</span>
              </button>
            </div>
          )}

          {/* Granular Pipeline Toggles */}
          <div className="flex flex-wrap items-center gap-4 pt-2 text-xs text-slate-300">
            {/* Target Clips Count */}
            <div className="flex items-center gap-2 bg-slate-900/80 px-3 py-1.5 rounded-xl border border-white/5">
              <span className="text-slate-400">Shorts Count:</span>
              <select
                value={targetClipsCount}
                onChange={(e) => setTargetClipsCount(Number(e.target.value))}
                className="bg-transparent text-emerald-400 font-bold focus:outline-none"
              >
                <option value={5}>5 Shorts</option>
                <option value={10}>10 Shorts (Recommended)</option>
                <option value={15}>15 Shorts</option>
                <option value={20}>20 Shorts</option>
              </select>
            </div>

            {/* Default Subtitle Style */}
            <div className="flex items-center gap-2 bg-slate-900/80 px-3 py-1.5 rounded-xl border border-white/5">
              <span className="text-slate-400">Subtitle Style:</span>
              <select
                value={subtitleStyle}
                onChange={(e) => setSubtitleStyle(e.target.value)}
                className="bg-transparent text-emerald-400 font-bold focus:outline-none capitalize"
              >
                <option value="hormozi">Alex Hormozi Style</option>
                <option value="mrbeast">MrBeast Style</option>
                <option value="podcast">Podcast Style</option>
                <option value="cinema">Cinema Style</option>
                <option value="motivational">Motivational Style</option>
              </select>
            </div>

            {/* Skip Sponsors */}
            <button
              type="button"
              onClick={() => setSkipSponsors(!skipSponsors)}
              className={`flex items-center gap-1.5 px-3 py-1.5 rounded-xl border transition ${
                skipSponsors
                  ? "bg-emerald-500/10 text-emerald-400 border-emerald-500/30"
                  : "bg-slate-900/60 text-slate-400 border-white/5"
              }`}
            >
              <Scissors className="w-3.5 h-3.5" />
              <span>Auto Skip Sponsors</span>
            </button>

            {/* Remove Silence */}
            <button
              type="button"
              onClick={() => setRemoveSilence(!removeSilence)}
              className={`flex items-center gap-1.5 px-3 py-1.5 rounded-xl border transition ${
                removeSilence
                  ? "bg-emerald-500/10 text-emerald-400 border-emerald-500/30"
                  : "bg-slate-900/60 text-slate-400 border-white/5"
              }`}
            >
              <VolumeX className="w-3.5 h-3.5" />
              <span>Remove Dead Air Pauses</span>
            </button>
          </div>
        </form>

        {/* Live Processing Pipeline Bar */}
        {isSubmitting && (
          <div className="p-6 rounded-2xl glass-panel border border-emerald-500/40 bg-emerald-950/20 space-y-3 animate-pulse mt-4">
            <div className="flex items-center justify-between text-xs font-mono">
              <span className="flex items-center gap-2 text-emerald-400 font-bold">
                <Loader2 className="w-4 h-4 animate-spin text-emerald-400" />
                {pipelineStep}
              </span>
              <span className="text-white font-bold bg-slate-900 px-2 py-0.5 rounded border border-white/10">
                {pipelinePercent}%
              </span>
            </div>
            <div className="w-full h-2.5 bg-slate-900 rounded-full overflow-hidden border border-white/5">
              <div
                className="h-full bg-gradient-to-r from-emerald-400 via-teal-300 to-blue-500 rounded-full transition-all duration-300"
                style={{ width: `${pipelinePercent}%` }}
              />
            </div>
            <p className="text-[11px] text-slate-400 font-mono">
              Whisper Large-v3 timestamps • OpenCV speaker reframing • 9:16 vertical crop
            </p>
          </div>
        )}
      </div>

      {/* Instant Success Banner after generation */}
      {justGeneratedId && (
        <div className="p-6 rounded-3xl glass-panel border-2 border-emerald-500/60 bg-gradient-to-r from-emerald-950/40 via-slate-900 to-teal-950/30 flex flex-col sm:flex-row items-center justify-between gap-5 shadow-2xl shadow-emerald-500/15 animate-bounce-sub">
          <div className="flex items-center gap-4">
            <div className="w-12 h-12 rounded-2xl bg-gradient-to-tr from-emerald-400 to-teal-200 text-black flex items-center justify-center font-black shadow-lg shadow-emerald-500/30">
              <Sparkles className="w-6 h-6 fill-current" />
            </div>
            <div>
              <div className="flex items-center gap-2">
                <h3 className="text-base font-extrabold text-white">🎉 Shorts Generated Successfully!</h3>
                <span className="px-2 py-0.5 rounded-full text-[10px] font-mono font-bold bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                  {clips.length} Shorts Ready
                </span>
              </div>
              <p className="text-xs text-slate-300 mt-1">
                Your YouTube video was analyzed with Whisper Large-v3 and reframed into high-retention 9:16 vertical shorts.
              </p>
            </div>
          </div>

          <Link
            href={`/editor/${justGeneratedId}`}
            className="w-full sm:w-auto px-6 py-3.5 rounded-2xl bg-emerald-500 hover:bg-emerald-400 text-black font-black text-xs sm:text-sm flex items-center justify-center gap-2 shadow-xl shadow-emerald-500/30 transition active:scale-95 whitespace-nowrap"
          >
            <span>Open Short in Studio Editor</span>
            <ArrowUpRight className="w-4 h-4" />
          </Link>
        </div>
      )}

      {/* Multi-step AI Pipeline Tracker */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 text-xs">
        <div className="p-3.5 rounded-xl glass-panel border border-white/5 space-y-1">
          <span className="text-slate-500 text-[10px] uppercase font-mono block">Step 2-3</span>
          <span className="font-bold text-white flex items-center gap-1.5">
            <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
            Whisper Large-v3
          </span>
          <p className="text-[11px] text-slate-400">Word-level timestamp precision</p>
        </div>

        <div className="p-3.5 rounded-xl glass-panel border border-white/5 space-y-1">
          <span className="text-slate-500 text-[10px] uppercase font-mono block">Step 4-5</span>
          <span className="font-bold text-white flex items-center gap-1.5">
            <Flame className="w-3.5 h-3.5 text-rose-400" />
            Viral Scoring &gt;85
          </span>
          <p className="text-[11px] text-slate-400">Curiosity, retention & emotions</p>
        </div>

        <div className="p-3.5 rounded-xl glass-panel border border-white/5 space-y-1">
          <span className="text-slate-500 text-[10px] uppercase font-mono block">Step 6</span>
          <span className="font-bold text-white flex items-center gap-1.5">
            <CheckCircle2 className="w-3.5 h-3.5 text-blue-400" />
            9:16 Smart Reframing
          </span>
          <p className="text-[11px] text-slate-400">OpenCV Face center & dynamic zooms</p>
        </div>

        <div className="p-3.5 rounded-xl glass-panel border border-white/5 space-y-1">
          <span className="text-slate-500 text-[10px] uppercase font-mono block">Step 7-8</span>
          <span className="font-bold text-white flex items-center gap-1.5">
            <Sparkles className="w-3.5 h-3.5 text-purple-400" />
            Animated Subtitles & 60fps
          </span>
          <p className="text-[11px] text-slate-400">Alex Hormozi & MrBeast styles</p>
        </div>
      </div>

      {/* Generated Viral Clips Section */}
      <div id="shorts-section" className="space-y-5">
        <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
          <div>
            <h2 className="text-lg font-bold text-white flex items-center gap-2">
              <Flame className="w-5 h-5 text-emerald-400" />
              <span>Generated Viral Shorts (Scored &gt; 85/100)</span>
            </h2>
            <p className="text-xs text-slate-400">
              Ranked strictly by AI viral prediction algorithm. Click any short to open the Studio Editor.
            </p>
          </div>

          <div className="flex items-center gap-2">
            <button
              onClick={() => alert("Batch export triggered for all selected clips!")}
              className="px-4 py-2 rounded-xl bg-slate-900 hover:bg-slate-800 border border-white/10 text-white font-bold text-xs flex items-center gap-1.5 transition"
            >
              <Download className="w-3.5 h-3.5 text-emerald-400" />
              <span>Batch Export All (1080p)</span>
            </button>
          </div>
        </div>

        {/* Clips Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
          {clips.map((clip) => (
            <ClipCard key={clip.id} clip={clip} />
          ))}
        </div>
      </div>
    </div>
  );
}
