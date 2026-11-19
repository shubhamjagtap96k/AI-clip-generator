export interface ViralScoreBreakdown {
  retention_prediction: number;
  curiosity_gap: number;
  emotional_intensity: number;
  surprise_factor: number;
  visual_activity: number;
  storytelling: number;
  educational_value: number;
  controversy?: number;
  humor_score?: number;
  speech_energy?: number;
}

export interface NarrativeTimestamps {
  hook: { start: number; end: number };
  main_value: { start: number; end: number };
  cta: { start: number; end: number };
}

export interface SubtitleWord {
  word: string;
  raw_word: string;
  start: number;
  end: number;
  confidence?: number;
  is_keyword?: boolean;
  emoji?: string | null;
}

export interface HookVariation {
  index: number;
  text: string;
  psychological_angle: string;
  predicted_retention_boost: string;
}

export interface ContentOptimizationVariant {
  variant_index?: number;
  shorts_title: string;
  seo_description: string;
  hashtags: string[];
  keywords: string[];
  thumbnail_text: string;
}

export interface BRollCue {
  keyword: string;
  start_time: number;
  end_time: number;
  duration?: number;
  asset_type: string;
  asset_title?: string;
  asset_url?: string;
}

export interface Clip {
  id: string;
  video_id: string;
  start_time: number;
  end_time: number;
  duration: number;
  viral_score: number;
  score_breakdown: ViralScoreBreakdown;
  narrative_timestamps: NarrativeTimestamps;
  viral_reasoning?: string;
  key_lesson?: string;
  emotional_statement?: string;
  surprising_fact?: string;
  subtitle_style: "hormozi" | "mrbeast" | "podcast" | "cinema" | "motivational";
  subtitle_language: string;
  subtitle_words?: SubtitleWord[];
  status: string;
  thumbnail_url?: string;
  preview_video_url?: string;
  final_video_url?: string;
  original_hook?: string;
  hook_variations?: HookVariation[];
  content_optimizations?: ContentOptimizationVariant[];
  b_roll_cues?: BRollCue[];
  created_at: string;
}

export interface Video {
  id: string;
  source_url: string;
  title: string;
  channel_name?: string;
  thumbnail_url?: string;
  duration_seconds: number;
  detected_language: string;
  status: "pending" | "downloading" | "transcribing" | "analyzing" | "generating_clips" | "completed" | "failed";
  progress_percentage: number;
  error_message?: string;
  created_at: string;
  clips_count: number;
}

export interface ExportJob {
  id: string;
  clip_id: string;
  resolution: string;
  fps: number;
  format: "mp4" | "mov";
  status: "queued" | "rendering" | "completed" | "failed";
  progress_percentage: number;
  download_url?: string;
  file_size_mb?: number;
  render_duration_seconds?: number;
  created_at: string;
}

export interface SubtitlePreset {
  id: string;
  name: string;
  fontname: string;
  fontsize: number;
  highlight_color: string;
  primary_color: string;
  uppercase: boolean;
  words_per_frame: number;
}
