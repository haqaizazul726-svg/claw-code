"""Game manager to coordinate game initialization and progression"""
from typing import Optional, List
from .models import GameState, Unit, Team, UnitType, Ability
from .engine import GameEngine
from .ai import AIPlayer


class GameManager:
    """Manages game initialization and progression"""

    def __init__(self):
        self.game_state: Optional[GameState] = None
        self.engine: Optional[GameEngine] = None
        self.ai: Optional[AIPlayer] = None

    def create_game(self, player_count: int = 2, enemy_count: int = 2) -> GameState:
        """Create a new game"""
        self.game_state = GameState()
        self.engine = GameEngine(self.game_state)
        self.ai = AIPlayer(self.game_state, self.engine)

        # Create player units
        player_positions = [(1, 1), (2, 2), (1, 3), (2, 4)]
        for i in range(player_count):
            unit = self._create_unit(
                name=f"Player {i+1}",
                unit_type=UnitType.WARRIOR if i % 2 == 0 else UnitType.MAGE,
                team=Team.PLAYER,
                x=player_positions[i][0],
                y=player_positions[i][1],
            )
            self.game_state.player_units.append(unit)

        # Create enemy units
        enemy_positions = [(8, 8), (9, 7), (8, 9), (9, 6)]
        for i in range(enemy_count):
            unit = self._create_unit(
                name=f"Enemy {i+1}",
                unit_type=UnitType.ARCHER if i % 2 == 0 else UnitType.HEALER,
                team=Team.ENEMY,
                x=enemy_positions[i][0],
                y=enemy_positions[i][1],
            )
            self.game_state.enemy_units.append(unit)

        return self.game_state

    def _create_unit(self, name: str, unit_type: UnitType, team: Team, x: int, y: int) -> Unit:
        """Create a unit with predefined stats"""
        unit = Unit(name=name, unit_type=unit_type, team=team, x=x, y=y)

        if unit_type == UnitType.WARRIOR:
            unit.max_hp = 150
            unit.hp = 150
            unit.attack = 15
            unit.defense = 10
            unit.speed = 4
            unit.abilities = [
                Ability(name="Strike", damage=10, range_=1, cost=1, description="Basic attack"),
                Ability(name="Power Attack", damage=20, range_=1, cost=2, description="Heavy attack"),
            ]

        elif unit_type == UnitType.MAGE:
            unit.max_hp = 80
            unit.hp = 80
            unit.attack = 8
            unit.defense = 3
            unit.speed = 6
            unit.abilities = [
                Ability(name="Fireball", damage=15, range_=3, cost=2, description="Area attack"),
                Ability(name="Heal", healing=30, range_=2, cost=2, description="Heal nearby ally"),
            ]

        elif unit_type == UnitType.ARCHER:
            unit.max_hp = 100
            unit.hp = 100
            unit.attack = 12
            unit.defense = 5
            unit.speed = 7
            unit.abilities = [
                Ability(name="Shot", damage=12, range_=4, cost=1, description="Ranged attack"),
                Ability(name="Aimed Shot", damage=20, range_=4, cost=2, description="Powerful ranged attack"),
            ]

        elif unit_type == UnitType.HEALER:
            unit.max_hp = 90
            unit.hp = 90
            unit.attack = 5
            unit.defense = 4
            unit.speed = 5
            unit.abilities = [
                Ability(name="Heal", healing=40, range_=3, cost=1, description="Heal ally"),
                Ability(name="Group Heal", healing=20, range_=2, cost=2, description="Heal all nearby allies"),
            ]

        return unit

    def get_game_state(self) -> Optional[GameState]:
        """Get current game state"""
        return self.game_state

    def is_player_turn(self) -> bool:
        """Check if it's the player's turn"""
        if not self.game_state:
            return False
        current_unit = self.game_state.get_current_unit()
        return current_unit and current_unit.team == Team.PLAYER

    def is_enemy_turn(self) -> bool:
        """Check if it's the enemy's turn"""
        if not self.game_state:
            return False
        current_unit = self.game_state.get_current_unit()
        return current_unit and current_unit.team == Team.ENEMY

    def process_enemy_turn(self) -> str:
        """Process the enemy's turn"""
        if not self.ai:
            return "AI not initialized"
        return self.ai.take_turn()
