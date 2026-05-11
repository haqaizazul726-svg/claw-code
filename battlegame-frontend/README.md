# Battleame Frontend

React + TypeScript frontend for the turn-based battle game.

## Installation

```bash
npm install
```

## Development

```bash
npm run dev
```

The app will start on `http://localhost:3000` and proxy API calls to `http://localhost:5000`.

## Build

```bash
npm run build
```

## Project Structure

- `src/components/` - React components (GameBoard, UnitPanel, GameInfo)
- `src/types.ts` - TypeScript interfaces
- `src/api.ts` - API client
- `src/App.tsx` - Main app component

## Features

- Turn-based tactical battle game
- Interactive game board (10x10 grid)
- Unit selection and movement
- Ability usage system
- Real-time AI opponent
- Responsive UI
