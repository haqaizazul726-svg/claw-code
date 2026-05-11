"""Game engine for battle game"""
from typing import List, Optional, Tuple, Dict
from .models import GameState, Unit, Team, UnitType, Ability


class GameEngine:
    """Manages game logic and turn progression"""

    def __init__(self, game_state: GameState):
        self.game_state = game_state

    def move_unit(self, unit_id: str, new_x: int, new_y: int) -> Tuple[bool, str]:
        """Move a unit to a new position"""
        unit = self.game_state.get_unit_by_id(unit_id)
        if not unit:
            return False, "Unit not found"

        # Check if it's this unit's turn
        current_unit = self.game_state.get_current_unit()
        if current_unit != unit:
            return False, "Not this unit's turn"

        # Check if unit has action points
        if not unit.use_action_point(1):
            return False, "Not enough action points"

        # Validate coordinates
        if not (0 <= new_x < self.game_state.board_width and 
                0 <= new_y < self.game_state.board_height):
            return False, "Move out of bounds"

        # Check if tile is occupied
        for other in self.game_state.get_all_units():
            if other.id != unit_id and other.x == new_x and other.y == new_y:
                return False, "Tile occupied"

        # Move unit
        old_x, old_y = unit.x, unit.y
        unit.x, unit.y = new_x, new_y

        # Record move
        self.game_state.move_history.append({
            "turn": self.game_state.current_turn,
            "unit_id": unit_id,
            "action": "move",
            "from": (old_x, old_y),
            "to": (new_x, new_y),
        })

        return True, f"Moved {unit.name} to ({new_x}, {new_y})"

    def use_ability(self, unit_id: str, ability_name: str, target_id: str) -> Tuple[bool, str]:
        """Use an ability on a target"""
        unit = self.game_state.get_unit_by_id(unit_id)
        target = self.game_state.get_unit_by_id(target_id)

        if not unit:
            return False, "Unit not found"
        if not target:
            return False, "Target not found"

        # Check if it's this unit's turn
        current_unit = self.game_state.get_current_unit()
        if current_unit != unit:
            return False, "Not this unit's turn"

        # Find ability
        ability = None
        for a in unit.abilities:
            if a.name == ability_name:
                ability = a
                break

        if not ability:
            return False, "Ability not found"

        # Check action points
        if not unit.use_action_point(ability.cost):
            return False, "Not enough action points"

        # Check range
        if unit.distance_to(target) > ability.range_:
            return False, f"Target out of range (max range: {ability.range_})"

        # Apply ability
        result = ""
        if ability.damage > 0:
            if target.team == unit.team:
                return False, "Cannot target allies"
            actual_damage = target.take_damage(ability.damage + unit.attack)
            result = f"{unit.name} used {ability.name} on {target.name}, dealing {actual_damage} damage!"

        if ability.healing > 0:
            if target.team != unit.team:
                return False, "Can only heal allies"
            actual_healing = target.heal(ability.healing)
            result = f"{unit.name} used {ability.name} on {target.name}, healing {actual_healing} HP!"

        # Check if target died
        if not target.is_alive():
            result += f" {target.name} has been defeated!"
            self._check_win_condition()

        # Record ability use
        self.game_state.move_history.append({
            "turn": self.game_state.current_turn,
            "unit_id": unit_id,
            "action": "ability",
            "ability": ability.name,
            "target_id": target_id,
            "result": result,
        })

        return True, result

    def end_turn(self) -> Tuple[bool, str]:
        """End current unit's turn and move to next"""
        current_unit = self.game_state.get_current_unit()
        if not current_unit:
            return False, "No current unit"

        self.game_state.get_next_unit()

        next_unit = self.game_state.get_current_unit()
        if next_unit:
            return True, f"Turn ended. Now it's {next_unit.name}'s turn (Team: {next_unit.team.value})"
        return True, "Turn ended"

    def _check_win_condition(self):
        """Check if game is over"""
        player_alive = any(u.is_alive() for u in self.game_state.player_units)
        enemy_alive = any(u.is_alive() for u in self.game_state.enemy_units)

        if not player_alive:
            self.game_state.game_over = True
            self.game_state.winner = Team.ENEMY
        elif not enemy_alive:
            self.game_state.game_over = True
            self.game_state.winner = Team.PLAYER

    def get_valid_moves(self, unit_id: str) -> List[Tuple[int, int]]:
        """Get list of valid move positions for a unit"""
        unit = self.game_state.get_unit_by_id(unit_id)
        if not unit or not unit.action_points:
            return []

        valid_moves = []
        # Simple movement: adjacent tiles within action points
        max_distance = unit.action_points

        for x in range(self.game_state.board_width):
            for y in range(self.game_state.board_height):
                # Check if tile is within movement range
                distance = abs(unit.x - x) + abs(unit.y - y)  # Manhattan distance
                if 0 < distance <= max_distance:
                    # Check if tile is not occupied
                    occupied = any(
                        u.x == x and u.y == y for u in self.game_state.get_all_units()
                        if u.id != unit_id
                    )
                    if not occupied:
                        valid_moves.append((x, y))

        return valid_moves
