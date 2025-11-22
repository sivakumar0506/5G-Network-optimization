from flask import Flask, jsonify
import threading
import time
import random

# Flask App for Monitoring
app = Flask(__name__)

# Global variable to store the energy data
energy_data = {
    'bandwidth': 100,
    'energy_usage': 75,
    'users': 150
}

# Function to monitor energy usage every 2 seconds with random values
def monitor_energy():
    global energy_data
    while True:
        # Simulate random changes in energy usage based on random values
        energy_data['bandwidth'] = random.randint(50, 500)  # Random bandwidth between 50 and 500 Mbps
        energy_data['energy_usage'] = random.randint(50, 150)  # Random energy usage between 50 and 150
        energy_data['users'] = random.randint(100, 500)  # Random number of users between 100 and 500
        
        print(f"Energy Data Updated: {energy_data}")
        time.sleep(2)  # Wait for 2 seconds before the next update

@app.route('/')
def home():
    return "Welcome to the Energy Optimization System!"

@app.route('/energy', methods=['GET'])
def get_energy_data():
    return jsonify(energy_data)

if __name__ == '__main__':
    # Start the background thread for energy monitoring
    threading.Thread(target=monitor_energy, daemon=True).start()
    
    print("Starting Energy Optimization System...")
    app.run(debug=True, host='127.0.0.1', port=5000)
