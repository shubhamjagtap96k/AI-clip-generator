import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  reactStrictMode: true,
  images: {
    domains: ["i.ytimg.com", "img.youtube.com", "assets.shortify.ai", "images.unsplash.com"],
  },
  webpack: (config) => {
    config.watchOptions = {
      ignored: ["**/node_modules", "**/.git", "C:/*.sys", "C:/*.tmp", "C:/*.log*"],
    };
    return config;
  },
  async rewrites() {
    return [
      {
        source: "/api/backend/:path*",
        destination: "http://localhost:8000/api/v1/:path*",
      },
      {
        source: "/storage/:path*",
        destination: "http://localhost:8000/storage/:path*",
      },
    ];
  },
};

export default nextConfig;
