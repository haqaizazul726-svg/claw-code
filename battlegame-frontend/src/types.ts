export interface Unit {
  id: string;
  name: string;
  type: string;
  team: string;
  x: number;
  y: number;
  hp: number;
  max_hp: number;
  attack: number;
  defense: number;
  speed: number;
  action_points: number;
  max_action_points: number;
  abilities: Ability[];
}

export interface Ability {
  name: string;
  damage: number;
  healing: number;
  range: number;
  cost: number;
  description: string;
}

export interface GameState {
  id: string;
  player_units: Unit[];
  enemy_units: Unit[];
  current_turn: number;
  board_width: number;
  board_height: number;
  game_over: boolean;
  winner: string | null;
  current_unit_id: string | null;
}

export interface GameResponse {
  status: string;
  message: string;
  game?: GameState;
  is_player_turn?: boolean;
}
