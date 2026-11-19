"use client";

import React, { useState, useEffect, useRef } from "react";
import { Play, Pause, RotateCcw, Volume2, VolumeX, Maximize2, Sparkles, Smartphone, Eye } from "lucide-react";
import { Clip, SubtitleWord } from "@/types";
import { SUBTITLE_PRESETS } from "@/lib/presets";

interface VideoPlayerProps {
  clip: Clip;
  activeStyle: string;
  showBRoll?: boolean;
}

export function VideoPlayer916({ clip, activeStyle, showBRoll = true }: VideoPlayerProps) {
  const [isPlaying, setIsPlaying] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const [isMuted, setIsMuted] = useState(false);
  const videoRef = useRef<HTMLVideoElement>(null);

  const styleConfig = SUBTITLE_PRESETS[activeStyle] || SUBTITLE_PRESETS.hormozi;

  // Handle Play/Pause
  const togglePlay = () => {
    if (!videoRef.current) return;
    if (isPlaying) {
      videoRef.current.pause();
      setIsPlaying(false);
    } else {
      videoRef.current.play();
      setIsPlaying(true);
    }
  };

  const handleTimeUpdate = () => {
    if (videoRef.current) {
      setCurrentTime(videoRef.current.currentTime);
    }
  };

  // Find currently active words based on relative playback time
  const currentWords = (clip.subtitle_words || []).filter(
    (w) => currentTime >= w.start && currentTime <= w.end + 0.3
  );

  // Check if B-roll overlay is currently active
  const activeBRoll = showBRoll && (clip.b_roll_cues || []).find(
    (b) => currentTime >= b.start_time && currentTime <= b.end_time
  );

  return (
    <div className="flex flex-col items-center justify-center p-4">
      {/* 9:16 Smartphone Mockup Frame */}
      <div className="relative w-[320px] sm:w-[350px] h-[580px] sm:h-[630px] rounded-[40px] p-3 bg-gradient-to-b from-slate-700 via-slate-900 to-black shadow-2xl shadow-emerald-500/10 border-4 border-slate-800 flex flex-col items-center justify-between overflow-hidden select-none">
        
        {/* Dynamic Island / Speaker Notch */}
        <div className="absolute top-4 z-40 w-24 h-5 rounded-full bg-black/90 flex items-center justify-center gap-2 border border-white/10">
          <div className="w-2.5 h-2.5 rounded-full bg-slate-900 border border-slate-700"></div>
          <div className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse"></div>
        </div>

        {/* Video Canvas Container (9:16 Aspect) */}
        <div className="relative w-full h-full rounded-[30px] overflow-hidden bg-black flex items-center justify-center">
          
          {/* Main Video Stream */}
          <video
            ref={videoRef}
            src={clip.preview_video_url || "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4"}
            className="w-full h-full object-cover"
            loop
            playsInline
            muted={isMuted}
            onError={(e) => {
              const target = e.currentTarget;
              if (target.src !== "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4") {
                target.src = "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4";
                target.load();
              }
            }}
            onTimeUpdate={handleTimeUpdate}
            onClick={togglePlay}
          />

          {/* AI Smart Reframing / Centroid Tag */}
          <div className="absolute top-12 left-4 z-30 flex items-center gap-1.5 px-2 py-1 rounded-full bg-black/60 backdrop-blur-md border border-white/10 text-[10px] text-slate-300 font-mono">
            <Eye className="w-3 h-3 text-emerald-400" />
            <span>Face Centered (EMA Pan)</span>
          </div>

          {/* Active B-Roll Visual Indicator Overlay */}
          {activeBRoll && (
            <div className="absolute top-12 right-4 z-30 flex items-center gap-1 px-2.5 py-1 rounded-full bg-purple-600/80 backdrop-blur-md border border-purple-400/40 text-[10px] font-bold text-white animate-pulse">
              <Sparkles className="w-3 h-3" />
              <span>B-Roll: {activeBRoll.keyword}</span>
            </div>
          )}

          {/* Animated Subtitles Container */}
          <div className="absolute bottom-20 left-0 right-0 z-30 px-6 flex flex-col items-center justify-center pointer-events-none text-center">
            {currentWords.length > 0 ? (
              <div className="flex flex-wrap items-center justify-center gap-x-2 gap-y-1 animate-bounce-sub">
                {currentWords.map((w, idx) => (
                  <span
                    key={idx}
                    style={{
                      fontFamily: styleConfig.fontname,
                      fontSize: `${styleConfig.fontsize}px`,
                      color: w.is_keyword ? styleConfig.highlight_color : styleConfig.primary_color,
                      textTransform: styleConfig.uppercase ? "uppercase" : "none",
                      textShadow: "0 2px 8px rgba(0,0,0,0.9), 0 0 16px rgba(0,0,0,0.8)",
                      WebkitTextStroke: "1.5px black",
                    }}
                    className={`font-black tracking-wide transition-transform ${
                      w.is_keyword ? "scale-110 drop-shadow-[0_0_12px_rgba(0,255,102,0.8)]" : ""
                    }`}
                  >
                    {w.word}
                  </span>
                ))}
              </div>
            ) : (
              <div className="opacity-0 h-8">Placeholder</div>
            )}
          </div>

          {/* Center Play/Pause Overlay Indicator on click */}
          {!isPlaying && (
            <button
              onClick={togglePlay}
              className="absolute inset-0 z-20 flex items-center justify-center bg-black/30 backdrop-blur-[2px] transition hover:bg-black/20"
            >
              <div className="w-16 h-16 rounded-full bg-emerald-500/90 text-black flex items-center justify-center shadow-lg shadow-emerald-500/40 hover:scale-110 transition">
                <Play className="w-7 h-7 fill-current ml-1" />
              </div>
            </button>
          )}

          {/* Bottom Progress Bar */}
          <div className="absolute bottom-3 left-4 right-4 z-30 flex items-center gap-2">
            <span className="text-[10px] font-mono text-slate-400">
              {currentTime.toFixed(1)}s
            </span>
            <div className="flex-1 h-1 bg-white/20 rounded-full overflow-hidden">
              <div
                className="h-full bg-gradient-to-r from-emerald-400 to-blue-500 transition-all duration-100"
                style={{ width: `${(currentTime / (clip.duration || 25)) * 100}%` }}
              />
            </div>
            <span className="text-[10px] font-mono text-slate-400">
              {clip.duration.toFixed(1)}s
            </span>
          </div>

        </div>

      </div>

      {/* External Player Control Toolbar */}
      <div className="mt-4 flex items-center gap-4 bg-slate-900/80 px-5 py-2.5 rounded-full border border-white/10 shadow-lg">
        <button
          onClick={togglePlay}
          className="p-2 rounded-full hover:bg-white/10 text-slate-200 hover:text-white transition"
          title={isPlaying ? "Pause" : "Play"}
        >
          {isPlaying ? <Pause className="w-4 h-4" /> : <Play className="w-4 h-4 fill-current" />}
        </button>

        <button
          onClick={() => {
            if (videoRef.current) {
              videoRef.current.currentTime = 0;
              setCurrentTime(0);
            }
          }}
          className="p-2 rounded-full hover:bg-white/10 text-slate-200 hover:text-white transition"
          title="Restart"
        >
          <RotateCcw className="w-4 h-4" />
        </button>

        <button
          onClick={() => setIsMuted(!isMuted)}
          className="p-2 rounded-full hover:bg-white/10 text-slate-200 hover:text-white transition"
          title={isMuted ? "Unmute" : "Mute"}
        >
          {isMuted ? <VolumeX className="w-4 h-4 text-rose-400" /> : <Volume2 className="w-4 h-4 text-emerald-400" />}
        </button>

        <div className="h-4 w-[1px] bg-white/10" />

        <div className="text-xs text-slate-400 font-mono flex items-center gap-1.5">
          <Smartphone className="w-3.5 h-3.5 text-blue-400" />
          <span>9:16 Vertical (1080x1920)</span>
        </div>
      </div>
    </div>
  );
}
