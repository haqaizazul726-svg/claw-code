"""Flask API endpoints for the battle game"""
from flask import Blueprint, request, jsonify
from .game_manager import GameManager
from .models import GameState

# Create blueprint
battlegame_bp = Blueprint('battlegame', __name__, url_prefix='/api/battlegame')

# Global game manager instance
game_manager = GameManager()


@battlegame_bp.route('/new', methods=['POST'])
def new_game():
    """Create a new game"""
    data = request.get_json() or {}
    player_count = data.get('player_count', 2)
    enemy_count = data.get('enemy_count', 2)
    
    game_state = game_manager.create_game(player_count, enemy_count)
    
    return jsonify({
        'status': 'success',
        'message': 'Game created',
        'game': game_state.to_dict()
    }), 201


@battlegame_bp.route('/state', methods=['GET'])
def get_state():
    """Get current game state"""
    game_state = game_manager.get_game_state()
    
    if not game_state:
        return jsonify({'status': 'error', 'message': 'No game in progress'}), 404
    
    return jsonify({
        'status': 'success',
        'game': game_state.to_dict()
    }), 200


@battlegame_bp.route('/move', methods=['POST'])
def move_unit():
    """Move a unit"""
    data = request.get_json()
    
    if not data or 'unit_id' not in data or 'x' not in data or 'y' not in data:
        return jsonify({'status': 'error', 'message': 'Missing parameters'}), 400
    
    game_state = game_manager.get_game_state()
    if not game_state:
        return jsonify({'status': 'error', 'message': 'No game in progress'}), 404
    
    engine = __import__('.engine', fromlist=['GameEngine']).GameEngine(game_state)
    success, message = engine.move_unit(data['unit_id'], data['x'], data['y'])
    
    return jsonify({
        'status': 'success' if success else 'error',
        'message': message,
        'game': game_state.to_dict()
    }), 200 if success else 400


@battlegame_bp.route('/ability', methods=['POST'])
def use_ability():
    """Use an ability on a target"""
    data = request.get_json()
    
    if not data or 'unit_id' not in data or 'ability_name' not in data or 'target_id' not in data:
        return jsonify({'status': 'error', 'message': 'Missing parameters'}), 400
    
    game_state = game_manager.get_game_state()
    if not game_state:
        return jsonify({'status': 'error', 'message': 'No game in progress'}), 404
    
    engine = __import__('.engine', fromlist=['GameEngine']).GameEngine(game_state)
    success, message = engine.use_ability(data['unit_id'], data['ability_name'], data['target_id'])
    
    return jsonify({
        'status': 'success' if success else 'error',
        'message': message,
        'game': game_state.to_dict()
    }), 200 if success else 400


@battlegame_bp.route('/end-turn', methods=['POST'])
def end_turn():
    """End current unit's turn"""
    game_state = game_manager.get_game_state()
    if not game_state:
        return jsonify({'status': 'error', 'message': 'No game in progress'}), 404
    
    engine = __import__('.engine', fromlist=['GameEngine']).GameEngine(game_state)
    success, message = engine.end_turn()
    
    # If it's now an enemy turn, process it
    if game_manager.is_enemy_turn() and not game_state.game_over:
        ai_result = game_manager.process_enemy_turn()
        message = f"{message}\n{ai_result}"
    
    return jsonify({
        'status': 'success' if success else 'error',
        'message': message,
        'game': game_state.to_dict(),
        'is_player_turn': game_manager.is_player_turn()
    }), 200 if success else 400


@battlegame_bp.route('/valid-moves/<unit_id>', methods=['GET'])
def get_valid_moves(unit_id):
    """Get valid moves for a unit"""
    game_state = game_manager.get_game_state()
    if not game_state:
        return jsonify({'status': 'error', 'message': 'No game in progress'}), 404
    
    engine = __import__('.engine', fromlist=['GameEngine']).GameEngine(game_state)
    moves = engine.get_valid_moves(unit_id)
    
    return jsonify({
        'status': 'success',
        'unit_id': unit_id,
        'valid_moves': moves
    }), 200
