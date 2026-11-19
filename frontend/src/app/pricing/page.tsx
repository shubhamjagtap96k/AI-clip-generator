"use client";

import React, { useState } from "react";
import Link from "next/link";
import { Check, Sparkles, Zap, Shield, HelpCircle, ArrowRight } from "lucide-react";

const TIERS = [
  {
    name: "Free",
    id: "free",
    price: 0,
    description: "Try out Shortify AI and repurpose your first long videos.",
    features: [
      "3 videos / month",
      "Up to 5 shorts per video",
      "720p & 1080p Export (30fps)",
      "Alex Hormozi & MrBeast styles",
      "Standard viral scoring (>85 filter)",
      "Standard queue priority",
      "Watermark on exported shorts"
    ],
    cta: "Get Started Free",
    popular: false
  },
  {
    name: "Starter",
    id: "starter",
    price: 19,
    description: "Essential toolkit for rising YouTubers and TikTok creators.",
    features: [
      "30 videos / month",
      "Up to 10 shorts per video",
      "1080x1920 Full HD (60fps)",
      "All 5 viral subtitle styles",
      "Hook Improvement AI (5 variants)",
      "Automated B-Roll generation",
      "No watermarks",
      "Commercial rights included"
    ],
    cta: "Upgrade to Starter",
    popular: false
  },
  {
    name: "Creator",
    id: "creator",
    price: 49,
    description: "Maximum audience retention for professional creators & podcasts.",
    features: [
      "100 videos / month",
      "Unlimited shorts generation",
      "60 FPS cinema rendering (MP4 & MOV)",
      "Multi-language subtitles (8 languages)",
      "Auto sponsor & silence removal",
      "10x SEO title & hashtag generator",
      "Priority GPU rendering queue",
      "Custom brand typography & colors"
    ],
    cta: "Start Creator Trial",
    popular: true
  },
  {
    name: "Agency",
    id: "agency",
    price: 99,
    description: "For agencies, media companies, and high-volume video editors.",
    features: [
      "Unlimited videos / month",
      "Multi-user Team Workspace (up to 10 seats)",
      "Batch YouTube URL processing (10 at once)",
      "Custom B-roll library integration",
      "Dedicated high-speed GPU cluster",
      "Full REST API & Webhook access",
      "Custom white-label branding",
      "24/7 dedicated support & SLA"
    ],
    cta: "Get Agency Access",
    popular: false
  }
];

export default function PricingPage() {
  const [billingCycle, setBillingCycle] = useState<"monthly" | "yearly">("monthly");

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16 space-y-16">
      
      {/* Header */}
      <div className="text-center space-y-4 max-w-3xl mx-auto">
        <span className="text-xs font-bold font-mono uppercase tracking-wider text-emerald-400 bg-emerald-500/10 px-3 py-1 rounded-full border border-emerald-500/20">
          Transparent Pricing
        </span>
        <h1 className="text-3xl sm:text-5xl font-black text-white tracking-tight">
          Supercharge Your Short-Form Distribution
        </h1>
        <p className="text-sm sm:text-base text-slate-400">
          Turn your existing long-form content library into an autonomous viral audience magnet. Start free, upgrade as you grow.
        </p>

        {/* Monthly vs Annual Toggle */}
        <div className="inline-flex items-center gap-3 p-1 rounded-full glass-panel border border-white/10 mt-4">
          <button
            onClick={() => setBillingCycle("monthly")}
            className={`px-4 py-1.5 rounded-full text-xs font-bold transition ${
              billingCycle === "monthly" ? "bg-emerald-500 text-black shadow-md shadow-emerald-500/20" : "text-slate-400 hover:text-white"
            }`}
          >
            Monthly
          </button>
          <button
            onClick={() => setBillingCycle("yearly")}
            className={`px-4 py-1.5 rounded-full text-xs font-bold transition flex items-center gap-1.5 ${
              billingCycle === "yearly" ? "bg-emerald-500 text-black shadow-md shadow-emerald-500/20" : "text-slate-400 hover:text-white"
            }`}
          >
            <span>Yearly</span>
            <span className="text-[10px] bg-black/40 px-1.5 py-0.5 rounded-full text-emerald-300">Save 20%</span>
          </button>
        </div>
      </div>

      {/* Pricing Cards Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 items-stretch">
        {TIERS.map((tier) => {
          const price = billingCycle === "yearly" && tier.price > 0 ? Math.round(tier.price * 0.8) : tier.price;
          return (
            <div
              key={tier.id}
              className={`rounded-3xl p-6 flex flex-col justify-between transition-all duration-300 relative ${
                tier.popular
                  ? "glass-panel border-2 border-emerald-500 shadow-2xl shadow-emerald-500/20 bg-gradient-to-b from-[#161A28] to-[#0D0F18] scale-105 z-10"
                  : "glass-panel border border-white/10 hover:border-white/20"
              }`}
            >
              {tier.popular && (
                <div className="absolute -top-3.5 left-1/2 -translate-x-1/2 px-3 py-1 rounded-full bg-emerald-500 text-black font-extrabold text-[10px] uppercase tracking-wider shadow-md">
                  Most Popular
                </div>
              )}

              <div className="space-y-4">
                <div>
                  <h3 className="text-lg font-bold text-white">{tier.name}</h3>
                  <p className="text-xs text-slate-400 mt-1 min-h-[32px]">{tier.description}</p>
                </div>

                <div className="flex items-baseline gap-1">
                  <span className="text-4xl font-black text-white">${price}</span>
                  <span className="text-xs text-slate-400 font-mono">/month</span>
                </div>

                <div className="h-[1px] bg-white/10 my-4" />

                {/* Features List */}
                <div className="space-y-2.5 text-xs">
                  {tier.features.map((f, i) => (
                    <div key={i} className="flex items-start gap-2.5">
                      <Check className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                      <span className="text-slate-300 leading-snug">{f}</span>
                    </div>
                  ))}
                </div>
              </div>

              <div className="pt-8">
                <Link
                  href="/dashboard"
                  className={`w-full py-3 rounded-xl font-bold text-xs flex items-center justify-center gap-2 transition active:scale-95 ${
                    tier.popular
                      ? "bg-emerald-500 hover:bg-emerald-400 text-black shadow-lg shadow-emerald-500/25"
                      : "bg-slate-900 hover:bg-slate-800 border border-white/10 text-white"
                  }`}
                >
                  <span>{tier.cta}</span>
                  <ArrowRight className="w-3.5 h-3.5" />
                </Link>
              </div>
            </div>
          );
        })}
      </div>

      {/* Feature Comparison Matrix & FAQ */}
      <div className="glass-panel p-8 rounded-3xl border border-white/10 space-y-6">
        <h3 className="text-xl font-bold text-white text-center">Frequently Asked Questions</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 text-xs leading-relaxed text-slate-300">
          <div className="space-y-1.5 p-4 rounded-xl bg-slate-900/50 border border-white/5">
            <span className="font-bold text-white text-sm block">How does the Viral Clip Engine work?</span>
            <p>
              Our engine combines Whisper Large-v3 word timestamps with a proprietary 10-point psychological scoring formula (retention, curiosity gap, emotional intensity, surprise, storytelling) to select moments scoring strictly above 85/100.
            </p>
          </div>
          <div className="space-y-1.5 p-4 rounded-xl bg-slate-900/50 border border-white/5">
            <span className="font-bold text-white text-sm block">How does 16:9 to 9:16 smart cropping work?</span>
            <p>
              We run OpenCV and MediaPipe Face Mesh on each frame, computing exponential moving average (EMA) smoothed camera pans that center the active speaker without jitter, with dynamic punch-in zooms during speech volume surges.
            </p>
          </div>
          <div className="space-y-1.5 p-4 rounded-xl bg-slate-900/50 border border-white/5">
            <span className="font-bold text-white text-sm block">Which subtitle styles are supported?</span>
            <p>
              Shortify AI features 5 presets: Alex Hormozi (high contrast yellow/green uppercase), MrBeast (vibrant stroke with bounce), Podcast, Cinema, and Motivational, with automatic emoji injection and 8 language translations.
            </p>
          </div>
          <div className="space-y-1.5 p-4 rounded-xl bg-slate-900/50 border border-white/5">
            <span className="font-bold text-white text-sm block">Can I batch process multiple YouTube links?</span>
            <p>
              Yes! On Creator and Agency plans, you can paste up to 10 YouTube URLs simultaneously. Background Celery workers fan out processing in parallel.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}
