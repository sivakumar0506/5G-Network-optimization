import random
from flask import Flask, jsonify

app = Flask(__name__)

BANDWIDTH_FACTOR = 0.2  
RANGE_FACTORS = {'north': 1.0, 'south': 1.0, 'east': 0.8, 'west': 0.9} 
def calculate_bandwidth(users, direction):
    range_factor = RANGE_FACTORS.get(direction, 1.0)  
    bandwidth = users * BANDWIDTH_FACTOR * range_factor
    return bandwidth

@app.route('/energy', methods=['GET'])
def get_energy_data():
    users_north = random.randint(50, 300)
    users_south = random.randint(50, 300)
    users_east = random.randint(50, 300)
    users_west = random.randint(50, 300)

    bandwidth_north = calculate_bandwidth(users_north, 'north')
    bandwidth_south = calculate_bandwidth(users_south, 'south')
    bandwidth_east = calculate_bandwidth(users_east, 'east')
    bandwidth_west = calculate_bandwidth(users_west, 'west')

    total_bandwidth = bandwidth_north + bandwidth_south + bandwidth_east + bandwidth_west
    total_energy_usage = total_bandwidth * 0.33  
    result = {
        'north': {'users': users_north, 'bandwidth': bandwidth_north},
        'south': {'users': users_south, 'bandwidth': bandwidth_south},
        'east': {'users': users_east, 'bandwidth': bandwidth_east},
        'west': {'users': users_west, 'bandwidth': bandwidth_west},
        'total_bandwidth': total_bandwidth,
        'total_energy_usage': total_energy_usage,
    }

    return jsonify(result)

@app.route('/')
def home():
    return "Welcome to the Energy Optimization System!"

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
