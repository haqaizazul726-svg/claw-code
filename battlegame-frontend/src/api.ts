import axios from 'axios';
import { GameState, GameResponse } from './types';

const API_BASE = '/api/battlegame';

export const gameAPI = {
  newGame: async (playerCount = 2, enemyCount = 2): Promise<GameState> => {
    const response = await axios.post<GameResponse>(`${API_BASE}/new`, {
      player_count: playerCount,
      enemy_count: enemyCount
    });
    return response.data.game!;
  },

  getState: async (): Promise<GameState> => {
    const response = await axios.get<GameResponse>(`${API_BASE}/state`);
    return response.data.game!;
  },

  moveUnit: async (unitId: string, x: number, y: number): Promise<GameResponse> => {
    const response = await axios.post<GameResponse>(`${API_BASE}/move`, {
      unit_id: unitId,
      x,
      y
    });
    return response.data;
  },

  useAbility: async (unitId: string, abilityName: string, targetId: string): Promise<GameResponse> => {
    const response = await axios.post<GameResponse>(`${API_BASE}/ability`, {
      unit_id: unitId,
      ability_name: abilityName,
      target_id: targetId
    });
    return response.data;
  },

  endTurn: async (): Promise<GameResponse> => {
    const response = await axios.post<GameResponse>(`${API_BASE}/end-turn`);
    return response.data;
  },

  getValidMoves: async (unitId: string): Promise<[number, number][]> => {
    const response = await axios.get<{ status: string; valid_moves: [number, number][] }>(
      `${API_BASE}/valid-moves/${unitId}`
    );
    return response.data.valid_moves;
  }
};
