import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Enable React strict mode for better development experience
  reactStrictMode: true,

  // Disable powered by header for security
  poweredByHeader: false,

  // Allow images from external sources if needed
  images: {
    domains: [],
    unoptimized: false,
  },

  // Environment variables that can be used in the browser
  env: {
    NEXT_PUBLIC_API_URL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:3000',
  },
};

export default nextConfig;
