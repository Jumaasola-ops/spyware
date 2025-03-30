from flask import Flask, jsonify
from datetime import datetime
import random

app = Flask(__name__)

# Improved mock data structure
MOCK_DATA = {
    "device_info": {
        "id": f"SIM-DEVICE-{random.randint(1000, 9999)}",
        "model": "Pixel 6 (Simulated)"
    },
    "contacts": [
        {"name": "John Doe (SIMULATED)", "number": "+1234567890"},
        {"name": "Jane Smith (SIMULATED)", "number": "+9876543210"}
    ],
    "messages": [
        {
            "from": "+1234567890", 
            "text": "SIMULATED: Meeting at 3PM", 
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    ]
}

@app.route('/')
def index():
    """Redirect to the API data endpoint."""
    return jsonify({
        "message": "Welcome to the Safe C2 Server. Use /api/data to access the simulation data."
    })

@app.route('/api/data', methods=['GET'])
def get_data():
    """Safe data endpoint for training"""
    return jsonify({
        "status": "SIMULATION_SUCCESS",
        "data": MOCK_DATA
    })

if __name__ == '__main__':
    print("✅ Safe C2 Server running on http://localhost:5000")
    print("    - Endpoint: /api/data")
    app.run(host='127.0.0.1', port=5000)