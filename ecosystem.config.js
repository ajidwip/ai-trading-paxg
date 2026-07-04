module.exports = {
  apps: [
    {
      name: "ai-trading-sequence",
      script: "main.py",
      cwd: "/opt/ai-trading-sequence",
      interpreter: "/opt/ai-trading-sequence/venv/bin/python",
      autorestart: true
    },
    {
      name: "ai-api-sequence",
      script: "api.py",
      cwd: "/opt/ai-trading-sequence",
      interpreter: "/opt/ai-trading-sequence/venv/bin/python",
      autorestart: true
    },
    {
      name: "dashboard-sequence",
      script: "/opt/ai-trading-sequence/venv/bin/python",
      args: "-m http.server 8083",
      cwd: "/opt/ai-trading-sequence/dashboard",
      autorestart: true
    }
  ]
}