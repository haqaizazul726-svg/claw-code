# 🎮 Battle Game - Full Stack Implementation

A complete turn-based tactical battle game with a Python Flask backend and React TypeScript frontend.

## 📋 Overview

This is a fully functional battle game featuring:

### Backend (Python Flask)
- **Game Engine**: Turn-based tactical combat system
- **Unit System**: 4 different unit types (Warrior, Mage, Archer, Healer)
- **Abilities**: Each unit has unique special abilities with costs and effects
- **AI**: Computer opponent that makes strategic decisions
- **State Management**: Complete game state tracking and history
- **REST API**: Full API for all game operations

### Frontend (React + TypeScript)
- **Interactive Game Board**: 10x10 grid-based tactical board
- **Unit Management**: Click to select units, view stats, and use abilities
- **Movement System**: Visual indication of valid moves
- **Ability System**: Drag-and-drop ability usage with range indicators
- **Real-time Updates**: Live game state updates
- **Responsive Design**: Works on desktop and tablet

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+ and npm
- Git

### Installation

1. **Clone and setup**:
```bash
cd c:\Users\Sony\Documents\GitHub\claw-code
```

2. **Install Python dependencies**:
```bash
pip install -r requirements.txt
```

3. **Install frontend dependencies**:
```bash
cd battlegame-frontend
npm install
cd ..
```

### Running the Game

#### Option 1: Automated (Windows)
```bash
start-game.bat
```

#### Option 2: Automated (macOS/Linux)
```bash
bash start-game.sh
```

#### Option 3: Manual

Terminal 1 - Start backend:
```bash
python server.py
```

Terminal 2 - Start frontend:
```bash
cd battlegame-frontend
npm run dev
```

Then open [http://localhost:3000](http://localhost:3000) in your browser.

## 🎮 How to Play

### Game Setup
- 2 player units (Warriors/Mages) start on the left
- 2 enemy units (Archers/Healers) start on the right
- Game is turn-based, alternating between units

### Player Turn
1. **Select Unit**: Click on one of your units (blue highlight)
2. **View Stats**: See unit stats in the right panel
3. **Move**: Click on highlighted green tiles to move
4. **Use Ability**: Click an ability button, then click a target
5. **End Turn**: Click "End Turn" button

### Abilities

**Warrior**:
- Strike (1 AP): Basic attack
- Power Attack (2 AP): Heavy attack

**Mage**:
- Fireball (2 AP): Long-range area attack
- Heal (2 AP): Heal nearby ally

**Archer**:
- Shot (1 AP): Ranged attack
- Aimed Shot (2 AP): Powerful ranged attack

**Healer**:
- Heal (1 AP): Heal single ally
- Group Heal (2 AP): Heal all nearby allies

### Win Condition
- Defeat all enemy units to win
- Game ends when one team has no units alive

## 📁 Project Structure

```
claw-code/
├── src/battlegame/              # Backend game engine
│   ├── __init__.py
│   ├── models.py                # Game entities (Unit, GameState, etc.)
│   ├── engine.py                # Game logic (moves, abilities)
│   ├── ai.py                    # AI player
│   ├── game_manager.py          # Game orchestration
│   └── api.py                   # Flask API endpoints
├── battlegame-frontend/         # React frontend
│   ├── src/
│   │   ├── components/          # React components
│   │   │   ├── GameBoard.tsx
│   │   │   ├── UnitPanel.tsx
│   │   │   └── GameInfo.tsx
│   │   ├── App.tsx              # Main app
│   │   ├── api.ts               # API client
│   │   └── types.ts             # TypeScript interfaces
│   ├── package.json
│   └── vite.config.ts
├── server.py                    # Flask server
├── requirements.txt             # Python dependencies
├── start-game.sh                # Linux/macOS startup script
└── start-game.bat               # Windows startup script
```

## 🔌 API Endpoints

### Game Management
- `POST /api/battlegame/new` - Create new game
- `GET /api/battlegame/state` - Get current game state

### Actions
- `POST /api/battlegame/move` - Move a unit
- `POST /api/battlegame/ability` - Use an ability
- `POST /api/battlegame/end-turn` - End current unit's turn
- `GET /api/battlegame/valid-moves/<unit_id>` - Get valid moves

## 🏗️ Architecture

### Backend Flow
```
Client Request
     ↓
Flask Server
     ↓
API Blueprint (api.py)
     ↓
Game Manager (game_manager.py)
     ↓
Game Engine (engine.py)
     ↓
Game State (models.py)
     ↓
Response to Client
```

### Frontend Flow
```
User Interaction
     ↓
React Component
     ↓
API Client (api.ts)
     ↓
REST API
     ↓
Update Game State
     ↓
Re-render Components
```

## 🤖 AI System

The AI player:
- Evaluates available abilities
- Prioritizes offensive abilities
- Moves towards nearest enemy
- Adapts to tactical situations
- Heals allies when necessary

## 🎨 UI Features

- **Dark Theme**: Optimized for gaming
- **Color Coded Teams**: Blue for player, Red for enemy
- **Health Bars**: Visual unit health indication
- **Action Points**: Shows remaining actions per unit
- **Turn Indicator**: Clear indication of whose turn it is
- **Battle Log**: Displays last action taken

## 🧪 Testing

Run the game and test:
1. Create a new game
2. Move a unit to valid positions
3. Use different abilities
4. Watch AI respond
5. Complete a full battle

## 📝 Notes

- Game data is stored in memory (resets on server restart)
- All moves are validated on the backend
- AI makes decisions every turn automatically
- Game can be reset with "New Game" button

## 🔧 Troubleshooting

### Port Already in Use
- Backend (5000): `lsof -ti:5000 | xargs kill -9`
- Frontend (3000): `lsof -ti:3000 | xargs kill -9`

### CORS Issues
- Frontend proxy configured in `vite.config.ts`
- Backend has CORS enabled with Flask-CORS

### Dependencies Missing
- Run: `pip install -r requirements.txt`
- Run: `cd battlegame-frontend && npm install`

## 📚 Future Enhancements

- [ ] Multiplayer support (local)
- [ ] Save/load game state
- [ ] Additional unit types
- [ ] Map editor
- [ ] Sound effects and music
- [ ] Animations
- [ ] Mobile app version
- [ ] Database persistence
- [ ] Leaderboards

## 📄 License

This project is part of the claw-code repository.

---

**Enjoy the game!** 🎮⚔️
