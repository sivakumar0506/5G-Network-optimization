import csv
import random
import time
from datetime import datetime

# Function to simulate traffic
def simulate_traffic():
    """Simulate traffic patterns with random user counts."""
    return random.randint(0, 300)  # Random traffic between 0 and 300 users

# Function to determine base station mode
def determine_base_station_mode(traffic, threshold=50):
    """
    Determine whether the base station should be in normal or sleep mode.
    :param traffic: Number of users currently connected.
    :param threshold: Traffic threshold for sleep mode.
    :return: 'Active' or 'Sleep'.
    """
    return "Sleep" if traffic < threshold else "Active"

# File to store the output data
csv_file = "base_station_activity.csv"

# Create and write the header to the CSV file
with open(csv_file, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "Traffic", "Base Station Mode"])

# Simulation loop
print("Starting Base Station Sleep Mode simulation. Press Ctrl+C to stop.")
try:
    while True:
        # Simulate traffic
        current_traffic = simulate_traffic()
        
        # Determine base station mode
        base_station_mode = determine_base_station_mode(current_traffic)

        # Get the current timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Print the output to the console
        print(f"Timestamp: {timestamp}, Traffic: {current_traffic}, Base Station Mode: {base_station_mode}")

        # Write the output to the CSV file
        with open(csv_file, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, current_traffic, base_station_mode])

        # Pause for a second before the next iteration
        time.sleep(1)

except KeyboardInterrupt:
    print("\nSimulation stopped.")
    print(f"Data saved to {csv_file}")
