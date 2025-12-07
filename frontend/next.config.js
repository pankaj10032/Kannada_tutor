/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  async rewrites() {
    // Get backend port from environment or try to detect
    // Default to 5000, but will try common ports if needed
    const backendPort = process.env.BACKEND_PORT || process.env.PORT || '5000';
    
    console.log(`📡 Frontend configured to use backend port: ${backendPort}`);
    console.log(`💡 If backend uses different port, set BACKEND_PORT environment variable`);
    
    return [
      {
        source: '/api/:path*',
        destination: `http://localhost:${backendPort}/api/:path*`,
      },
    ];
  },
};

module.exports = nextConfig;

