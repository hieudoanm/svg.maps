import type { NextConfig } from 'next';

const NODE_ENV = process.env.NODE_ENV ?? 'development';

const nextConfig: NextConfig = {
  turbopack: {
    rules: {
      '*.css': {
        loaders: ['@tailwindcss/turbopack'],
      },
    },
  },
  transpilePackages: ['@svg-maps/data'],

  output: 'export',
  trailingSlash: true,
  // GitHub Pages project site lives under /svg.maps/
  basePath: NODE_ENV === 'production' ? '/svg.maps' : '',
  assetPrefix: NODE_ENV === 'production' ? '/svg.maps' : '',
  images: { unoptimized: true },
};

export default nextConfig;
