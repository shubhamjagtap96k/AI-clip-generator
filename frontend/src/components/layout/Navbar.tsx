"use client";

import React from "react";
import Link from "next/link";
import { Sparkles, Video, Flame, CreditCard, Layers, Github } from "lucide-react";

export function Navbar() {
  return (
    <header className="sticky top-0 z-50 w-full glass-panel border-b border-white/10 bg-[#090A0F]/80 backdrop-blur-md">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
        {/* Brand Logo */}
        <Link href="/" className="flex items-center gap-3 group">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-emerald-500 via-blue-500 to-purple-600 p-[1px] shadow-lg shadow-emerald-500/20 group-hover:shadow-emerald-500/40 transition">
            <div className="w-full h-full bg-[#090A0F] rounded-[11px] flex items-center justify-center">
              <Flame className="w-5 h-5 text-emerald-400 group-hover:scale-110 transition" />
            </div>
          </div>
          <div>
            <div className="flex items-center gap-1.5">
              <span className="text-xl font-extrabold tracking-tight bg-gradient-to-r from-white via-slate-100 to-slate-400 bg-clip-text text-transparent">
                Shortify<span className="text-emerald-400">.ai</span>
              </span>
              <span className="text-[10px] uppercase font-bold tracking-wider px-1.5 py-0.5 rounded bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                v1.0
              </span>
            </div>
          </div>
        </Link>

        {/* Navigation Links */}
        <nav className="hidden md:flex items-center gap-6 text-sm font-medium text-slate-300">
          <Link href="/dashboard" className="flex items-center gap-2 hover:text-white transition">
            <Video className="w-4 h-4 text-emerald-400" />
            Dashboard
          </Link>
          <Link href="/editor/clip-001" className="flex items-center gap-2 hover:text-white transition">
            <Sparkles className="w-4 h-4 text-purple-400" />
            Studio Editor
          </Link>
          <Link href="/pricing" className="flex items-center gap-2 hover:text-white transition">
            <CreditCard className="w-4 h-4 text-blue-400" />
            Pricing
          </Link>
        </nav>

        {/* Right CTA */}
        <div className="flex items-center gap-3">
          <Link
            href="/dashboard"
            className="flex items-center gap-2 text-xs font-semibold px-4 py-2 rounded-lg bg-emerald-500 hover:bg-emerald-400 text-black shadow-md shadow-emerald-500/20 transition active:scale-95"
          >
            <Sparkles className="w-3.5 h-3.5" />
            Generate Shorts
          </Link>
        </div>
      </div>
    </header>
  );
}
