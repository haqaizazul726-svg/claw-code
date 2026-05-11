import React, { useState, useEffect } from 'react';
import { gameAPI } from './api';
import { GameBoard } from './components/GameBoard';
import { UnitPanel } from './components/UnitPanel';
import { GameInfo } from './components/GameInfo';
import { Unit, GameState } from './types';
import './App.css';

function App() {
  const [gameState, setGameState] = useState<GameState | null>(null);
  const [selectedUnit, setSelectedUnit] = useState<Unit | null>(null);
  const [validMoves, setValidMoves] = useState<[number, number][]>([]);
  const [selectedAbility, setSelectedAbility] = useState<string | null>(null);
  const [message, setMessage] = useState<string>('');
  const [isPlayerTurn, setIsPlayerTurn] = useState(false);
  const [loading, setLoading] = useState(false);

  // Initialize game
  useEffect(() => {
    initializeGame();
  }, []);

  // Auto-process enemy turns
  useEffect(() => {
    if (gameState && !gameState.game_over && !isPlayerTurn && selectedUnit?.team === 'enemy') {
      const timer = setTimeout(() => {
        // Enemy turn is handled by backend
        updateGameState();
      }, 1000);
      return () => clearTimeout(timer);
    }
  }, [isPlayerTurn, gameState]);

  const initializeGame = async () => {
    try {
      setLoading(true);
      const newGame = await gameAPI.newGame(2, 2);
      setGameState(newGame);
      setIsPlayerTurn(true);
      setMessage('Game started! Select a unit to begin.');
    } catch (error) {
      setMessage('Error initializing game');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  const updateGameState = async () => {
    try {
      const state = await gameAPI.getState();
      setGameState(state);
      setIsPlayerTurn(state.current_unit_id ? state.player_units.some(u => u.id === state.current_unit_id) : false);
    } catch (error) {
      console.error(error);
    }
  };

  const handleTileClick = async (x: number, y: number) => {
    if (!gameState || !selectedUnit || selectedAbility) return;

    if (selectedAbility) {
      // Find target at this position
      const targetUnit = [...gameState.player_units, ...gameState.enemy_units].find(
        u => u.x === x && u.y === y
      );
      if (targetUnit) {
        await handleAbilityUse(targetUnit);
      }
    } else {
      // Move unit
      try {
        const response = await gameAPI.moveUnit(selectedUnit.id, x, y);
        setGameState(response.game!);
        setMessage(response.message);
        setValidMoves([]);
      } catch (error) {
        setMessage('Error moving unit');
        console.error(error);
      }
    }
  };

  const handleUnitClick = async (unit: Unit) => {
    if (!gameState) return;

    setSelectedUnit(unit);
    setSelectedAbility(null);

    if (unit.team === 'player') {
      try {
        const moves = await gameAPI.getValidMoves(unit.id);
        setValidMoves(moves);
      } catch (error) {
        console.error(error);
      }
    }
  };

  const handleAbilityClick = (abilityName: string) => {
    if (selectedAbility === abilityName) {
      setSelectedAbility(null);
    } else {
      setSelectedAbility(abilityName);
      setValidMoves([]);
    }
  };

  const handleAbilityUse = async (target: Unit) => {
    if (!gameState || !selectedUnit || !selectedAbility) return;

    try {
      const response = await gameAPI.useAbility(selectedUnit.id, selectedAbility, target.id);
      setGameState(response.game!);
      setMessage(response.message);
      setSelectedAbility(null);
      setValidMoves([]);
    } catch (error) {
      setMessage('Error using ability');
      console.error(error);
    }
  };

  const handleEndTurn = async () => {
    if (!gameState || !isPlayerTurn) return;

    try {
      setLoading(true);
      const response = await gameAPI.endTurn();
      setGameState(response.game!);
      setMessage(response.message);
      setIsPlayerTurn(response.is_player_turn ?? false);
      setSelectedUnit(null);
      setValidMoves([]);
      setSelectedAbility(null);
    } catch (error) {
      setMessage('Error ending turn');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  if (!gameState) {
    return <div className="loading">Initializing game...</div>;
  }

  return (
    <div className="app">
      <div className="game-container">
        <div className="left-panel">
          <GameInfo gameState={gameState} isPlayerTurn={isPlayerTurn} message={message} />
        </div>

        <div className="center-panel">
          <GameBoard
            gameState={gameState}
            selectedUnit={selectedUnit}
            validMoves={validMoves}
            onTileClick={handleTileClick}
            onUnitClick={handleUnitClick}
          />

          <div className="controls">
            <button
              className="btn btn-primary"
              onClick={handleEndTurn}
              disabled={!isPlayerTurn || loading || gameState.game_over}
            >
              {loading ? 'Processing...' : 'End Turn'}
            </button>
            <button
              className="btn btn-secondary"
              onClick={initializeGame}
              disabled={loading}
            >
              New Game
            </button>
          </div>
        </div>

        <div className="right-panel">
          <UnitPanel unit={selectedUnit} onAbilityClick={handleAbilityClick} />
        </div>
      </div>
    </div>
  );
}

export default App;
