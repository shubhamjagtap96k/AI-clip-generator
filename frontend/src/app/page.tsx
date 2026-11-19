"use client";

import React from "react";
import Link from "next/link";
import {
  Sparkles,
  Flame,
  ArrowRight,
  Play,
  CheckCircle2,
  Zap,
  TrendingUp,
  Brain,
  Video,
  Layers,
  Globe,
  Clock,
  Scissors
} from "lucide-react";

export default function HomePage() {
  return (
    <div className="space-y-24 pb-20 overflow-hidden">
      
      {/* Hero Section */}
      <section className="relative pt-20 sm:pt-28 pb-12 overflow-hidden">
        {/* Glow Spheres */}
        <div className="absolute top-1/4 left-1/2 -translate-x-1/2 w-[600px] h-[350px] bg-emerald-500/15 blur-[140px] pointer-events-none rounded-full" />
        <div className="absolute top-1/3 left-1/3 w-[400px] h-[300px] bg-purple-500/15 blur-[120px] pointer-events-none rounded-full" />

        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center relative z-10 space-y-8">
          
          <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full glass-panel border border-emerald-500/30 text-emerald-400 text-xs font-bold uppercase tracking-wider animate-pulse">
            <Flame className="w-4 h-4 fill-current" />
            <span>AI Viral Moment Detection Engine (&gt;85 Score Threshold)</span>
          </div>

          <h1 className="text-4xl sm:text-6xl lg:text-7xl font-black text-white tracking-tight leading-[1.08] max-w-4xl mx-auto">
            Turn 1 Long Video Into <br />
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-emerald-400 via-teal-300 to-blue-500">
              10 Viral Shorts
            </span> In 60 Seconds.
          </h1>

          <p className="text-sm sm:text-lg text-slate-300 max-w-2xl mx-auto leading-relaxed">
            Shortify AI combines <strong>Whisper Large-v3</strong>, multimodal emotion detection, 
            <strong> OpenCV 9:16 smart reframing</strong>, and Alex Hormozi animated subtitles to generate ready-to-upload YouTube Shorts, TikToks, and Reels.
          </p>

          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 pt-4">
            <Link
              href="/dashboard"
              className="w-full sm:w-auto px-8 py-4 rounded-2xl bg-emerald-500 hover:bg-emerald-400 text-black font-extrabold text-sm sm:text-base flex items-center justify-center gap-2 shadow-xl shadow-emerald-500/30 transition active:scale-95"
            >
              <Sparkles className="w-5 h-5" />
              <span>Create Free Shorts Now</span>
              <ArrowRight className="w-4 h-4" />
            </Link>

            <Link
              href="/editor/clip-001"
              className="w-full sm:w-auto px-8 py-4 rounded-2xl glass-panel hover:bg-slate-900 border border-white/10 text-white font-bold text-sm sm:text-base flex items-center justify-center gap-2 transition"
            >
              <Play className="w-4 h-4 fill-current text-emerald-400" />
              <span>Explore Interactive Studio</span>
            </Link>
          </div>

          {/* Social Proof Stats */}
          <div className="pt-12 grid grid-cols-2 md:grid-cols-4 gap-6 max-w-4xl mx-auto text-center border-t border-white/5">
            <div>
              <span className="text-2xl sm:text-3xl font-black text-white font-mono">10x</span>
              <p className="text-xs text-slate-400 mt-0.5">Shorts From 1 Video</p>
            </div>
            <div>
              <span className="text-2xl sm:text-3xl font-black text-emerald-400 font-mono">&gt;85/100</span>
              <p className="text-xs text-slate-400 mt-0.5">Viral Score Threshold</p>
            </div>
            <div>
              <span className="text-2xl sm:text-3xl font-black text-blue-400 font-mono">8</span>
              <p className="text-xs text-slate-400 mt-0.5">Native Subtitle Languages</p>
            </div>
            <div>
              <span className="text-2xl sm:text-3xl font-black text-purple-400 font-mono">60 FPS</span>
              <p className="text-xs text-slate-400 mt-0.5">Full HD 1080x1920</p>
            </div>
          </div>
        </div>
      </section>

      {/* 8-Stage Autonomous Pipeline */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-8">
        <div className="text-center space-y-2">
          <span className="text-xs font-mono font-bold uppercase tracking-wider text-emerald-400">
            End-To-End Architecture
          </span>
          <h2 className="text-2xl sm:text-4xl font-black text-white">
            The Complete AI Repurposing Workflow
          </h2>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {[
            { step: "01", title: "YouTube Stream Ingestion", desc: "Downloads 1080p MP4 & extracts pristine 16kHz mono WAV audio.", icon: Video },
            { step: "02", title: "Whisper Large-v3", desc: "High-precision word-level timestamps and multi-lingual language detection.", icon: Brain },
            { step: "03", title: "Acoustic & Visual Analysis", desc: "Measures excitement, pitch (F0), speech energy, and OpenCV face trajectories.", icon: Zap },
            { step: "04", title: "Viral Scoring Engine", desc: "Computes 10-point weighted score. Only moments scoring >85/100 are selected.", icon: Flame },
            { step: "05", title: "16:9 → 9:16 Reframing", desc: "Smooth exponential moving average camera pan with dynamic punch-in zooms.", icon: Scissors },
            { step: "06", title: "Animated Subtitles", desc: "Hormozi & MrBeast styles with word bounce, keyword highlight, and emojis.", icon: Sparkles },
            { step: "07", title: "Hook Improvement AI", desc: "Rewrites first 3 seconds with 5 high-converting psychological hooks.", icon: TrendingUp },
            { step: "08", title: "60 FPS Master Export", desc: "Burns subtitles with libass and applies EBU R128 loudness normalization.", icon: Layers },
          ].map((item, i) => {
            const Icon = item.icon;
            return (
              <div key={i} className="glass-panel p-5 rounded-2xl border border-white/5 space-y-2 relative overflow-hidden group hover:border-emerald-500/30 transition">
                <span className="text-[10px] font-mono font-black text-slate-500 group-hover:text-emerald-400 transition">
                  STAGE {item.step}
                </span>
                <div className="flex items-center gap-2">
                  <Icon className="w-4 h-4 text-emerald-400" />
                  <h4 className="text-sm font-bold text-white">{item.title}</h4>
                </div>
                <p className="text-xs text-slate-400 leading-relaxed">{item.desc}</p>
              </div>
            );
          })}
        </div>
      </section>

      {/* Comparison against OpusClip, Vidyo.ai, Vizard AI, and Klap */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="glass-panel p-8 rounded-3xl border border-white/10 space-y-6">
          <div className="text-center space-y-2">
            <h3 className="text-xl sm:text-2xl font-black text-white">
              Why Shortify AI Outperforms Legacy Tools
            </h3>
            <p className="text-xs text-slate-400">
              Built by combining the best features of OpusClip, Vidyo.ai, Vizard, and Klap into one unified enterprise engine.
            </p>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs border-collapse">
              <thead>
                <tr className="border-b border-white/10 text-slate-400">
                  <th className="py-3 px-4 font-bold">Feature</th>
                  <th className="py-3 px-4 font-bold text-emerald-400">Shortify AI</th>
                  <th className="py-3 px-4 font-bold">OpusClip</th>
                  <th className="py-3 px-4 font-bold">Vidyo.ai</th>
                  <th className="py-3 px-4 font-bold">Klap App</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-white/5 text-slate-300">
                <tr>
                  <td className="py-3 px-4 font-semibold text-white">Viral Moment Threshold</td>
                  <td className="py-3 px-4 font-bold text-emerald-400">Strict &gt;85 Formula</td>
                  <td className="py-3 px-4">Proprietary Score</td>
                  <td className="py-3 px-4">Basic Chaptering</td>
                  <td className="py-3 px-4">Heuristic Split</td>
                </tr>
                <tr>
                  <td className="py-3 px-4 font-semibold text-white">AI Hook Rewriting (First 3s)</td>
                  <td className="py-3 px-4 font-bold text-emerald-400">5 Psychological Rewrites</td>
                  <td className="py-3 px-4 text-slate-500">Manual edit</td>
                  <td className="py-3 px-4 text-slate-500">Not supported</td>
                  <td className="py-3 px-4 text-slate-500">Not supported</td>
                </tr>
                <tr>
                  <td className="py-3 px-4 font-semibold text-white">Automated B-Roll Insertion</td>
                  <td className="py-3 px-4 font-bold text-emerald-400">Auto on static speech (&gt;3s)</td>
                  <td className="py-3 px-4">Manual stock search</td>
                  <td className="py-3 px-4 text-slate-500">Manual upload</td>
                  <td className="py-3 px-4 text-slate-500">Not supported</td>
                </tr>
                <tr>
                  <td className="py-3 px-4 font-semibold text-white">Smart 9:16 Face Centering</td>
                  <td className="py-3 px-4 font-bold text-emerald-400">OpenCV + EMA Smoothing + Zoom</td>
                  <td className="py-3 px-4">Auto Crop</td>
                  <td className="py-3 px-4">Auto Frame</td>
                  <td className="py-3 px-4">Face Tracking</td>
                </tr>
                <tr>
                  <td className="py-3 px-4 font-semibold text-white">Subtitle Styles</td>
                  <td className="py-3 px-4 font-bold text-emerald-400">Hormozi, MrBeast, Podcast, Cinema, Motivational</td>
                  <td className="py-3 px-4">3 Presets</td>
                  <td className="py-3 px-4">Standard Subtitles</td>
                  <td className="py-3 px-4">2 Presets</td>
                </tr>
                <tr>
                  <td className="py-3 px-4 font-semibold text-white">10x SEO Optimization Packs</td>
                  <td className="py-3 px-4 font-bold text-emerald-400">Included (Titles, SEO, Tags, Thumbs)</td>
                  <td className="py-3 px-4">1 Title only</td>
                  <td className="py-3 px-4 text-slate-500">None</td>
                  <td className="py-3 px-4 text-slate-500">None</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>

      {/* Bottom CTA */}
      <section className="max-w-4xl mx-auto px-4 text-center space-y-6">
        <h2 className="text-3xl sm:text-5xl font-black text-white tracking-tight">
          Ready To Explode Your Short-Form Growth?
        </h2>
        <p className="text-slate-400 text-sm max-w-xl mx-auto">
          Start repurposing long YouTube videos into high-retention shorts today. No video editing experience required.
        </p>
        <Link
          href="/dashboard"
          className="inline-flex items-center gap-2 px-8 py-4 rounded-2xl bg-emerald-500 hover:bg-emerald-400 text-black font-extrabold text-base shadow-xl shadow-emerald-500/30 transition active:scale-95"
        >
          <Sparkles className="w-5 h-5" />
          <span>Launch Shortify AI</span>
          <ArrowRight className="w-4 h-4" />
        </Link>
      </section>

    </div>
  );
}
