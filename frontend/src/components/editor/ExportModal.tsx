"use client";

import React, { useState } from "react";
import { Download, X, Check, Film, Loader2, Sparkles, Smartphone, CheckCircle } from "lucide-react";
import { triggerExport } from "@/lib/api";
import { ExportJob } from "@/types";

interface ExportModalProps {
  clipId: string;
  isOpen: boolean;
  onClose: () => void;
}

export function ExportModal({ clipId, isOpen, onClose }: ExportModalProps) {
  const [resolution, setResolution] = useState("1080x1920");
  const [fps, setFps] = useState<number>(60);
  const [format, setFormat] = useState<"mp4" | "mov">("mp4");
  const [isRendering, setIsRendering] = useState(false);
  const [exportJob, setExportJob] = useState<ExportJob | null>(null);

  if (!isOpen) return null;

  const handleStartExport = async () => {
    setIsRendering(true);
    try {
      const job = await triggerExport(clipId, resolution, fps, format);
      setExportJob(job);
    } catch (e) {
      console.error(e);
    } finally {
      setIsRendering(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-md">
      <div className="w-full max-w-md rounded-2xl glass-panel border border-white/10 bg-[#0E1017] p-6 space-y-6 shadow-2xl relative">
        {/* Close Button */}
        <button
          onClick={onClose}
          className="absolute top-4 right-4 p-1.5 rounded-full text-slate-400 hover:text-white hover:bg-white/10 transition"
        >
          <X className="w-5 h-5" />
        </button>

        {/* Modal Header */}
        <div className="space-y-1">
          <div className="flex items-center gap-2 text-emerald-400">
            <Film className="w-5 h-5" />
            <h3 className="text-lg font-bold text-white">Export Ready-to-Upload Short</h3>
          </div>
          <p className="text-xs text-slate-400">
            Optimized for YouTube Shorts, Instagram Reels, and TikTok algorithm standards.
          </p>
        </div>

        {/* Configuration Options */}
        {!exportJob ? (
          <div className="space-y-4 text-xs">
            {/* Resolution Selector */}
            <div className="space-y-2">
              <label className="font-semibold text-slate-300 block">Resolution (Vertical 9:16)</label>
              <div className="grid grid-cols-2 gap-2">
                <button
                  onClick={() => setResolution("1080x1920")}
                  className={`p-3 rounded-xl border text-center font-mono font-bold transition ${
                    resolution === "1080x1920"
                      ? "bg-slate-900 border-emerald-500 text-emerald-400 shadow-md shadow-emerald-500/10"
                      : "bg-slate-900/40 border-white/5 text-slate-400 hover:border-white/20"
                  }`}
                >
                  <span className="block text-sm">1080x1920</span>
                  <span className="text-[10px] text-slate-500 font-sans">Full HD (Recommended)</span>
                </button>
                <button
                  onClick={() => setResolution("720x1280")}
                  className={`p-3 rounded-xl border text-center font-mono font-bold transition ${
                    resolution === "720x1280"
                      ? "bg-slate-900 border-emerald-500 text-emerald-400 shadow-md shadow-emerald-500/10"
                      : "bg-slate-900/40 border-white/5 text-slate-400 hover:border-white/20"
                  }`}
                >
                  <span className="block text-sm">720x1280</span>
                  <span className="text-[10px] text-slate-500 font-sans">Fast Mobile Preview</span>
                </button>
              </div>
            </div>

            {/* Frame Rate (FPS) */}
            <div className="space-y-2">
              <label className="font-semibold text-slate-300 block">Frame Rate</label>
              <div className="grid grid-cols-2 gap-2">
                <button
                  onClick={() => setFps(60)}
                  className={`p-2.5 rounded-xl border text-center font-mono font-bold transition ${
                    fps === 60
                      ? "bg-slate-900 border-emerald-500 text-emerald-400"
                      : "bg-slate-900/40 border-white/5 text-slate-400 hover:border-white/20"
                  }`}
                >
                  60 FPS (Ultra Smooth)
                </button>
                <button
                  onClick={() => setFps(30)}
                  className={`p-2.5 rounded-xl border text-center font-mono font-bold transition ${
                    fps === 30
                      ? "bg-slate-900 border-emerald-500 text-emerald-400"
                      : "bg-slate-900/40 border-white/5 text-slate-400 hover:border-white/20"
                  }`}
                >
                  30 FPS (Standard)
                </button>
              </div>
            </div>

            {/* Container Format */}
            <div className="space-y-2">
              <label className="font-semibold text-slate-300 block">Video Format</label>
              <div className="grid grid-cols-2 gap-2">
                <button
                  onClick={() => setFormat("mp4")}
                  className={`p-2.5 rounded-xl border text-center font-mono font-bold uppercase transition ${
                    format === "mp4"
                      ? "bg-slate-900 border-emerald-500 text-emerald-400"
                      : "bg-slate-900/40 border-white/5 text-slate-400 hover:border-white/20"
                  }`}
                >
                  MP4 (H.264)
                </button>
                <button
                  onClick={() => setFormat("mov")}
                  className={`p-2.5 rounded-xl border text-center font-mono font-bold uppercase transition ${
                    format === "mov"
                      ? "bg-slate-900 border-emerald-500 text-emerald-400"
                      : "bg-slate-900/40 border-white/5 text-slate-400 hover:border-white/20"
                  }`}
                >
                  MOV (Apple ProRes)
                </button>
              </div>
            </div>

            {/* Audio Normalization Tag */}
            <div className="p-3 rounded-xl bg-slate-900/60 border border-white/5 flex items-center justify-between">
              <span className="text-slate-300">EBU R128 Audio Normalization</span>
              <span className="text-emerald-400 font-mono font-bold">-14 LUFS</span>
            </div>

            {/* Render Button */}
            <button
              onClick={handleStartExport}
              disabled={isRendering}
              className="w-full py-3 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-black font-bold text-sm flex items-center justify-center gap-2 shadow-lg shadow-emerald-500/25 transition active:scale-95 disabled:opacity-50"
            >
              {isRendering ? (
                <>
                  <Loader2 className="w-4 h-4 animate-spin" />
                  <span>Rendering 60 FPS Short...</span>
                </>
              ) : (
                <>
                  <Sparkles className="w-4 h-4" />
                  <span>Render Final Video</span>
                </>
              )}
            </button>
          </div>
        ) : (
          /* Success Screen */
          <div className="space-y-5 text-center py-4">
            <div className="w-16 h-16 rounded-full bg-emerald-500/20 text-emerald-400 border border-emerald-500/30 flex items-center justify-center mx-auto">
              <CheckCircle className="w-8 h-8" />
            </div>

            <div className="space-y-1">
              <h4 className="text-base font-bold text-white">Video Render Complete!</h4>
              <p className="text-xs text-slate-400">
                1080x1920 • 60 FPS • {exportJob.file_size_mb} MB • Rendered in {exportJob.render_duration_seconds}s
              </p>
            </div>

            <a
              href={exportJob.download_url}
              download
              className="w-full py-3 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-black font-bold text-sm flex items-center justify-center gap-2 shadow-lg shadow-emerald-500/25 transition active:scale-95"
            >
              <Download className="w-4 h-4" />
              <span>Download Ready Short</span>
            </a>

            <button
              onClick={() => setExportJob(null)}
              className="text-xs text-slate-400 hover:text-white"
            >
              Configure Another Export
            </button>
          </div>
        )}
      </div>
    </div>
  );
}
