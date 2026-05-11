"""Game models for battle game"""
from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional, Dict
import uuid


class UnitType(Enum):
    WARRIOR = "warrior"
    MAGE = "mage"
    ARCHER = "archer"
    HEALER = "healer"


class Team(Enum):
    PLAYER = "player"
    ENEMY = "enemy"


@dataclass
class Ability:
    """Represents a unit ability"""
    name: str
    damage: int = 0
    healing: int = 0
    range_: int = 1
    cost: int = 1  # Action points required
    description: str = ""

    def to_dict(self):
        return {
            "name": self.name,
            "damage": self.damage,
            "healing": self.healing,
            "range": self.range_,
            "cost": self.cost,
            "description": self.description,
        }


@dataclass
class Unit:
    """Represents a game unit"""
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = ""
    unit_type: UnitType = UnitType.WARRIOR
    team: Team = Team.PLAYER
    x: int = 0
    y: int = 0
    max_hp: int = 100
    hp: int = 100
    attack: int = 10
    defense: int = 5
    speed: int = 5
    action_points: int = 2
    max_action_points: int = 2
    abilities: List[Ability] = field(default_factory=list)

    def is_alive(self) -> bool:
        return self.hp > 0

    def take_damage(self, damage: int) -> int:
        """Take damage and return actual damage taken"""
        actual_damage = max(1, damage - self.defense // 2)
        self.hp = max(0, self.hp - actual_damage)
        return actual_damage

    def heal(self, amount: int) -> int:
        """Heal and return actual healing done"""
        old_hp = self.hp
        self.hp = min(self.max_hp, self.hp + amount)
        return self.hp - old_hp

    def use_action_point(self, cost: int = 1) -> bool:
        """Use action points, return True if successful"""
        if self.action_points >= cost:
            self.action_points -= cost
            return True
        return False

    def restore_action_points(self):
        """Restore action points at start of turn"""
        self.action_points = self.max_action_points

    def distance_to(self, other: "Unit") -> float:
        """Calculate distance to another unit"""
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "type": self.unit_type.value,
            "team": self.team.value,
            "x": self.x,
            "y": self.y,
            "hp": self.hp,
            "max_hp": self.max_hp,
            "attack": self.attack,
            "defense": self.defense,
            "speed": self.speed,
            "action_points": self.action_points,
            "max_action_points": self.max_action_points,
            "abilities": [a.to_dict() for a in self.abilities],
        }


@dataclass
class GameState:
    """Represents the entire game state"""
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    player_units: List[Unit] = field(default_factory=list)
    enemy_units: List[Unit] = field(default_factory=list)
    current_turn: int = 0
    current_player_index: int = 0
    board_width: int = 10
    board_height: int = 10
    game_over: bool = False
    winner: Optional[Team] = None
    move_history: List[Dict] = field(default_factory=list)

    def get_all_units(self) -> List[Unit]:
        return self.player_units + self.enemy_units

    def get_unit_by_id(self, unit_id: str) -> Optional[Unit]:
        for unit in self.get_all_units():
            if unit.id == unit_id:
                return unit
        return None

    def get_current_unit(self) -> Optional[Unit]:
        """Get the unit that should act this turn"""
        all_units = self.get_all_units()
        if not all_units:
            return None
        return all_units[self.current_player_index % len(all_units)]

    def get_next_unit(self):
        """Move to next unit's turn"""
        all_units = self.get_all_units()
        if not all_units:
            return

        # Restore action points on new turn
        self.current_player_index += 1
        if self.current_player_index >= len(all_units):
            self.current_player_index = 0
            self.current_turn += 1
            # Restore all units' action points
            for unit in all_units:
                unit.restore_action_points()

    def get_units_in_range(self, unit: Unit, range_: int) -> List[Unit]:
        """Get all enemy units in range"""
        targets = []
        for other in self.get_all_units():
            if other.team != unit.team and other.is_alive():
                if unit.distance_to(other) <= range_:
                    targets.append(other)
        return targets

    def to_dict(self):
        return {
            "id": self.id,
            "player_units": [u.to_dict() for u in self.player_units],
            "enemy_units": [u.to_dict() for u in self.enemy_units],
            "current_turn": self.current_turn,
            "board_width": self.board_width,
            "board_height": self.board_height,
            "game_over": self.game_over,
            "winner": self.winner.value if self.winner else None,
            "current_unit_id": self.get_current_unit().id if self.get_current_unit() else None,
        }
