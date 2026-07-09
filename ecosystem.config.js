module.exports = {
  apps: [
    {
      name: "ai-trading-paxg",
      script: "main.py",
      cwd: "/opt/ai-trading-paxg",
      interpreter: "/opt/ai-trading-paxg/venv/bin/python",
      autorestart: true
    },
    {
      name: "ai-api-paxg",
      script: "api.py",
      cwd: "/opt/ai-trading-paxg",
      interpreter: "/opt/ai-trading-paxg/venv/bin/python",
      autorestart: true
    },
    {
      name: "dashboard-paxg",
      script: "/opt/ai-trading-paxg/venv/bin/python",
      args: "-m http.server 8085",
      cwd: "/opt/ai-trading-paxg/dashboard",
      autorestart: true
    }
  ]
}