"""Test suite for battle game"""
import pytest
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from battlegame.models import (
    Unit, GameState, UnitType, Team, Ability
)
from battlegame.engine import GameEngine
from battlegame.game_manager import GameManager


class TestGameModels:
    """Test game models"""

    def test_unit_creation(self):
        unit = Unit(name="Warrior", unit_type=UnitType.WARRIOR, team=Team.PLAYER)
        assert unit.name == "Warrior"
        assert unit.team == Team.PLAYER
        assert unit.is_alive()

    def test_unit_damage(self):
        unit = Unit(name="Test", hp=100, max_hp=100, defense=5)
        damage_taken = unit.take_damage(20)
        assert unit.hp == 90
        assert damage_taken == 15  # 20 - (5/2)

    def test_unit_healing(self):
        unit = Unit(name="Test", hp=50, max_hp=100)
        healing = unit.heal(30)
        assert unit.hp == 80
        assert healing == 30

    def test_unit_death(self):
        unit = Unit(name="Test", hp=10)
        unit.take_damage(15)
        assert not unit.is_alive()
        assert unit.hp == 0

    def test_ability_creation(self):
        ability = Ability(name="Strike", damage=10, range_=1, cost=1)
        assert ability.name == "Strike"
        assert ability.damage == 10
        assert ability.cost == 1


class TestGameState:
    """Test game state"""

    def test_game_state_creation(self):
        state = GameState()
        assert state.board_width == 10
        assert state.board_height == 10
        assert not state.game_over

    def test_add_units(self):
        state = GameState()
        player_unit = Unit(name="Player", team=Team.PLAYER)
        enemy_unit = Unit(name="Enemy", team=Team.ENEMY)
        
        state.player_units.append(player_unit)
        state.enemy_units.append(enemy_unit)
        
        assert len(state.get_all_units()) == 2

    def test_get_unit_by_id(self):
        state = GameState()
        unit = Unit(name="Test", team=Team.PLAYER)
        state.player_units.append(unit)
        
        found = state.get_unit_by_id(unit.id)
        assert found == unit


class TestGameEngine:
    """Test game engine"""

    def setup_method(self):
        """Setup test game"""
        self.state = GameState()
        
        # Add player unit
        player_unit = Unit(
            name="Player",
            team=Team.PLAYER,
            x=0, y=0,
            hp=100, max_hp=100
        )
        player_unit.abilities = [
            Ability(name="Strike", damage=10, range_=1, cost=1)
        ]
        self.state.player_units.append(player_unit)
        
        # Add enemy unit
        enemy_unit = Unit(
            name="Enemy",
            team=Team.ENEMY,
            x=5, y=5,
            hp=100, max_hp=100
        )
        self.state.enemy_units.append(enemy_unit)
        
        self.engine = GameEngine(self.state)

    def test_move_unit(self):
        player_unit = self.state.player_units[0]
        success, msg = self.engine.move_unit(player_unit.id, 1, 0)
        
        assert success
        assert player_unit.x == 1
        assert player_unit.y == 0

    def test_move_out_of_bounds(self):
        player_unit = self.state.player_units[0]
        success, msg = self.engine.move_unit(player_unit.id, 20, 20)
        
        assert not success
        assert player_unit.x == 0  # Unchanged

    def test_end_turn(self):
        initial_turn = self.state.current_turn
        success, msg = self.engine.end_turn()
        
        assert success
        assert self.state.current_turn >= initial_turn


class TestGameManager:
    """Test game manager"""

    def test_create_game(self):
        manager = GameManager()
        game_state = manager.create_game(2, 2)
        
        assert game_state is not None
        assert len(game_state.player_units) == 2
        assert len(game_state.enemy_units) == 2

    def test_player_turn_detection(self):
        manager = GameManager()
        game_state = manager.create_game(2, 2)
        
        # Should be player's turn at start
        assert manager.is_player_turn()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
