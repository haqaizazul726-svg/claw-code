import React from 'react';
import { Unit } from '../types';
import './UnitPanel.css';

interface UnitPanelProps {
  unit: Unit | null;
  onAbilityClick: (abilityName: string) => void;
}

export const UnitPanel: React.FC<UnitPanelProps> = ({ unit, onAbilityClick }) => {
  if (!unit) {
    return <div className="unit-panel empty">Select a unit to view stats</div>;
  }

  const hpPercent = (unit.hp / unit.max_hp) * 100;

  return (
    <div className="unit-panel">
      <div className="unit-header">
        <h3>{unit.name}</h3>
        <span className={`unit-type ${unit.type}`}>{unit.type}</span>
      </div>

      <div className="unit-stats">
        <div className="stat">
          <label>HP</label>
          <div className="hp-bar">
            <div
              className="hp-fill"
              style={{ width: `${hpPercent}%` }}
            ></div>
          </div>
          <span className="hp-text">{unit.hp}/{unit.max_hp}</span>
        </div>

        <div className="stat-row">
          <div className="stat-item">
            <label>ATK</label>
            <span>{unit.attack}</span>
          </div>
          <div className="stat-item">
            <label>DEF</label>
            <span>{unit.defense}</span>
          </div>
          <div className="stat-item">
            <label>SPD</label>
            <span>{unit.speed}</span>
          </div>
        </div>

        <div className="stat">
          <label>Action Points</label>
          <span>{unit.action_points}/{unit.max_action_points}</span>
        </div>
      </div>

      {unit.abilities.length > 0 && (
        <div className="abilities">
          <h4>Abilities</h4>
          <div className="ability-list">
            {unit.abilities.map((ability) => (
              <button
                key={ability.name}
                className="ability-btn"
                onClick={() => onAbilityClick(ability.name)}
                disabled={unit.action_points < ability.cost}
                title={ability.description}
              >
                <div className="ability-name">{ability.name}</div>
                <div className="ability-cost">Cost: {ability.cost}AP</div>
                {ability.damage > 0 && <div className="ability-damage">DMG: {ability.damage}</div>}
                {ability.healing > 0 && <div className="ability-heal">HEAL: {ability.healing}</div>}
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};
