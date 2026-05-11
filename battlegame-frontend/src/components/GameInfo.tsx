import React from 'react';
import { GameState } from '../types';
import './GameInfo.css';

interface GameInfoProps {
  gameState: GameState;
  isPlayerTurn: boolean;
  message: string;
}

export const GameInfo: React.FC<GameInfoProps> = ({ gameState, isPlayerTurn, message }) => {
  const playerAlive = gameState.player_units.filter(u => u.hp > 0).length;
  const enemyAlive = gameState.enemy_units.filter(u => u.hp > 0).length;

  return (
    <div className="game-info">
      <div className="info-header">
        <h2>Battle Game</h2>
        <div className={`turn-indicator ${isPlayerTurn ? 'player' : 'enemy'}`}>
          {isPlayerTurn ? '🎮 Your Turn' : '⚔️ Enemy Turn'}
        </div>
      </div>

      <div className="info-stats">
        <div className="stat-block">
          <span className="stat-label">Turn:</span>
          <span className="stat-value">{gameState.current_turn}</span>
        </div>
        <div className="stat-block">
          <span className="stat-label">Player Units:</span>
          <span className="stat-value player">{playerAlive}/{gameState.player_units.length}</span>
        </div>
        <div className="stat-block">
          <span className="stat-label">Enemy Units:</span>
          <span className="stat-value enemy">{enemyAlive}/{gameState.enemy_units.length}</span>
        </div>
      </div>

      {gameState.game_over && (
        <div className={`game-over ${gameState.winner === 'player' ? 'victory' : 'defeat'}`}>
          <h3>{gameState.winner === 'player' ? '🎉 VICTORY!' : '💀 DEFEAT!'}</h3>
          <p>{gameState.winner === 'player' ? 'You defeated the enemy!' : 'You were defeated!'}</p>
        </div>
      )}

      {message && (
        <div className="message-log">
          <h4>Last Action:</h4>
          <p>{message}</p>
        </div>
      )}
    </div>
  );
};
