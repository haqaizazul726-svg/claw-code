# 🚀 Quick Start Guide - Battle Game

## ⚡ 30-Second Setup

### Windows
1. Open Command Prompt in the project folder
2. Run: `start-game.bat`
3. Wait for both windows to open
4. Play on http://localhost:3000

### macOS/Linux  
1. Open Terminal in the project folder
2. Run: `bash start-game.sh`
3. Both services will start
4. Play on http://localhost:3000

## 📌 Manual Setup (if scripts don't work)

### Terminal 1 - Backend
```bash
pip install -r requirements.txt
python server.py
# Server runs on http://localhost:5000
```

### Terminal 2 - Frontend
```bash
cd battlegame-frontend
npm install
npm run dev
# Frontend runs on http://localhost:3000
```

## 🎮 Game Controls

- **Click Unit**: Select your unit (blue highlight)
- **Click Green Tile**: Move to that location
- **Click Ability**: Select ability (see left side panel)
- **Click Target**: Click enemy to target ability
- **End Turn**: Click "End Turn" button

## 🎯 Objectives

1. **Win**: Defeat all enemy units
2. **Lose**: All your units are defeated

## 📊 Units

| Unit | HP | Attack | Defense | Speed | Abilities |
|------|-----|--------|---------|-------|-----------|
| Warrior | 150 | 15 | 10 | 4 | Strike, Power Attack |
| Mage | 80 | 8 | 3 | 6 | Fireball, Heal |
| Archer | 100 | 12 | 5 | 7 | Shot, Aimed Shot |
| Healer | 90 | 5 | 4 | 5 | Heal, Group Heal |

## ❌ Troubleshooting

**Port 5000 in use?**
- Windows: `netstat -ano | findstr :5000` then kill process
- Mac/Linux: `lsof -i :5000` then `kill -9 <PID>`

**Port 3000 in use?**
- Windows: `netstat -ano | findstr :3000` then kill process
- Mac/Linux: `lsof -i :3000` then `kill -9 <PID>`

**npm not found?**
- Install Node.js from nodejs.org

**pip not found?**
- Install Python from python.org

## 📚 Full Documentation

See [BATTLEGAME-README.md](BATTLEGAME-README.md) for detailed information.

## 🎮 Have Fun!

The game is fully playable. Start a game, select units, and battle the AI opponent!
