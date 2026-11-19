import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        background: "#090A0F",
        card: "#12131C",
        "card-border": "#1E2030",
        primary: {
          50: "#ecfdf5",
          500: "#10b981",
          600: "#059669",
        },
        accent: {
          purple: "#8B5CF6",
          blue: "#3B82F6",
          amber: "#F59E0B",
          rose: "#F43F5E",
          emerald: "#10B981"
        }
      },
      animation: {
        'pulse-glow': 'pulseGlow 2.5s infinite',
        'bounce-sub': 'bounceSub 0.25s ease-out',
      },
      keyframes: {
        pulseGlow: {
          '0%, 100%': { opacity: '0.6', transform: 'scale(1)' },
          '50%': { opacity: '1', transform: 'scale(1.03)' },
        },
        bounceSub: {
          '0%': { transform: 'scale(0.85)' },
          '60%': { transform: 'scale(1.15)' },
          '100%': { transform: 'scale(1.0)' },
        }
      }
    },
  },
  plugins: [],
};
export default config;
