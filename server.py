"""Flask server for battle game"""
# Terminal 1: python server.py
# Terminal 2: cd battlegame-frontend && npm install && npm run dev

import sys

try:
    from flask import Flask, jsonify  # type: ignore[import]
except ImportError:
    print("❌ Missing required package. Install with:")
    print("   pip install flask")
    sys.exit(1)

try:
    from flask_cors import CORS  # type: ignore[import]
except ImportError:
    CORS = lambda app, *args, **kwargs: app
    print("⚠️ flask-cors not installed, continuing without CORS support")

import os
import importlib.util

root_dir = os.path.abspath(os.path.dirname(__file__))
src_dir = os.path.join(root_dir, 'src')

# Add project root and optional src directory to path for local imports
if os.path.isdir(src_dir):
    sys.path.insert(0, src_dir)
sys.path.insert(0, root_dir)

try:
    battlegame_api = importlib.import_module('battlegame.api')
    battlegame_bp = battlegame_api.battlegame_bp
except (ImportError, ModuleNotFoundError):
    module_path = os.path.join(src_dir, 'battlegame', 'api.py')
    if not os.path.isfile(module_path):
        module_path = os.path.join(root_dir, 'battlegame', 'api.py')
    if os.path.isfile(module_path):
        spec = importlib.util.spec_from_file_location('battlegame.api', module_path)
        battlegame_api = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = battlegame_api
        spec.loader.exec_module(battlegame_api)
        battlegame_bp = getattr(battlegame_api, 'battlegame_bp')
    else:
        raise ImportError('Could not import battlegame.api from project sources')

app = Flask(__name__)
CORS(app)

# Register blueprints
app.register_blueprint(battlegame_bp)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'}), 200

@app.route('/', methods=['GET'])
def index():
    return jsonify({'message': 'Battle Game API Server'}), 200

if __name__ == '__main__':
    print("🎮 Battle Game Server starting on http://localhost:5000")
    app.run(debug=True, port=5000)
