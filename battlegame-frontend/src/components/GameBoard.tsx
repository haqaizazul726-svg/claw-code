import React from 'react';
import { Unit, GameState } from '../types';
import './GameBoard.css';

interface GameBoardProps {
  gameState: GameState;
  selectedUnit: Unit | null;
  validMoves: [number, number][];
  onTileClick: (x: number, y: number) => void;
  onUnitClick: (unit: Unit) => void;
}

export const GameBoard: React.FC<GameBoardProps> = ({
  gameState,
  selectedUnit,
  validMoves,
  onTileClick,
  onUnitClick
}) => {
  const boardSize = 10;
  const tileSize = 40;

  const getUnitAtPosition = (x: number, y: number): Unit | null => {
    const allUnits = [...gameState.player_units, ...gameState.enemy_units];
    return allUnits.find(u => u.x === x && u.y === y) || null;
  };

  const isValidMove = (x: number, y: number): boolean => {
    return validMoves.some(([mx, my]) => mx === x && my === y);
  };

  const getTileClass = (x: number, y: number): string => {
    let classes = 'tile';
    
    if (isValidMove(x, y)) {
      classes += ' valid-move';
    }
    
    if (selectedUnit && selectedUnit.x === x && selectedUnit.y === y) {
      classes += ' selected';
    }
    
    return classes;
  };

  return (
    <div className="game-board" style={{ 
      gridTemplateColumns: `repeat(${boardSize}, ${tileSize}px)`,
      gridTemplateRows: `repeat(${boardSize}, ${tileSize}px)`
    }}>
      {Array.from({ length: boardSize }).map((_, y) =>
        Array.from({ length: boardSize }).map((_, x) => {
          const unit = getUnitAtPosition(x, y);
          
          return (
            <div
              key={`${x}-${y}`}
              className={getTileClass(x, y)}
              onClick={() => {
                if (unit) {
                  onUnitClick(unit);
                } else {
                  onTileClick(x, y);
                }
              }}
              style={{
                width: `${tileSize}px`,
                height: `${tileSize}px`
              }}
            >
              {unit && (
                <div className={`unit ${unit.team}`}>
                  <div className="unit-name">{unit.name}</div>
                  <div className="unit-hp">{unit.hp}/{unit.max_hp}</div>
                </div>
              )}
            </div>
          );
        })
      )}
    </div>
  );
};
