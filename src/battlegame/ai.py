"""AI for enemy units"""
import random
from typing import Optional, Tuple
from .models import GameState, Unit, Team, UnitType, Ability
from .engine import GameEngine


class AIPlayer:
    """Simple AI for enemy units"""

    def __init__(self, game_state: GameState, engine: GameEngine):
        self.game_state = game_state
        self.engine = engine

    def take_turn(self) -> str:
        """Make AI take its turn"""
        current_unit = self.game_state.get_current_unit()

        if not current_unit or current_unit.team != Team.ENEMY:
            return "Not enemy turn"

        result = ""

        # Try to use an ability first
        ability_used, ability_result = self._try_use_ability(current_unit)
        if ability_used:
            result += ability_result + "\n"
        
        # Then try to move
        if current_unit.action_points > 0:
            move_used, move_result = self._try_move(current_unit)
            if move_used:
                result += move_result + "\n"

        # End turn
        self.engine.end_turn()
        result += "AI ended turn"

        return result.strip()

    def _try_use_ability(self, unit: Unit) -> Tuple[bool, str]:
        """Try to use an offensive ability"""
        if not unit.abilities or not unit.action_points:
            return False, ""

        # Get targets in range
        targets = []
        for ability in unit.abilities:
            for enemy in self.game_state.get_all_units():
                if (enemy.team != unit.team and enemy.is_alive() and
                    unit.distance_to(enemy) <= ability.range_):
                    if ability.damage > 0:
                        targets.append((enemy, ability))

        if not targets:
            return False, ""

        # Use first available ability on random target
        target, ability = random.choice(targets)
        success, msg = self.engine.use_ability(unit.id, ability.name, target.id)
        return success, msg

    def _try_move(self, unit: Unit) -> Tuple[bool, str]:
        """Try to move towards nearest enemy"""
        if unit.action_points < 1:
            return False, ""

        # Find nearest alive enemy
        nearest_enemy = None
        min_distance = float('inf')

        for enemy in self.game_state.get_all_units():
            if enemy.team != unit.team and enemy.is_alive():
                distance = unit.distance_to(enemy)
                if distance < min_distance:
                    min_distance = distance
                    nearest_enemy = enemy

        if not nearest_enemy:
            return False, ""

        # Move towards enemy
        dx = 0 if nearest_enemy.x == unit.x else (1 if nearest_enemy.x > unit.x else -1)
        dy = 0 if nearest_enemy.y == unit.y else (1 if nearest_enemy.y > unit.y else -1)

        new_x = unit.x + dx
        new_y = unit.y + dy

        # Validate move
        if (0 <= new_x < self.game_state.board_width and
            0 <= new_y < self.game_state.board_height):
            success, msg = self.engine.move_unit(unit.id, new_x, new_y)
            return success, msg

        return False, ""
