// PM2 process for the Bull Online Assessment on the Windows server.
// Start:   pm2 start deploy\windows\ecosystem.config.js   then   pm2 save
// Restart after editing .env:   pm2 restart bull-assessment
const path = require("path");
const root = path.resolve(__dirname, "..", "..");

module.exports = {
  apps: [
    {
      name: "bull-assessment",
      cwd: root,
      script: path.join(root, "serve_windows.py"),
      interpreter: path.join(root, ".venv", "Scripts", "python.exe"),
      exec_mode: "fork",
      instances: 1,
      autorestart: true,
      max_restarts: 20,
      restart_delay: 3000,
      env: { PYTHONUNBUFFERED: "1" },
    },
  ],
};
