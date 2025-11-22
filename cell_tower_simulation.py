import csv
import random
import time
from datetime import datetime

# Function to simulate user traffic
def simulate_user_traffic():
    """Simulate the number of users connected to a cell tower."""
    return random.randint(0, 300)  # Random traffic between 0 and 300 users

# Function to adjust power level based on user traffic
def adjust_power(users):
    """Adjust power level based on the number of users."""
    if users < 50:
        return 20  # Minimum power (20%)
    elif users < 200:
        return 50  # Moderate power (50%)
    else:
        return 100  # Maximum power (100%)

# File to store the output data
csv_file = "cell_tower_power_data.csv"

# Create and write the header to the CSV file
with open(csv_file, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "Users", "Power Level (%)"])

# Simulation loop
print("Starting simulation. Press Ctrl+C to stop.")
try:
    while True:
        # Simulate traffic and adjust power
        current_users = simulate_user_traffic()
        power_level = adjust_power(current_users)

        # Get the current timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Print the output to the console
        print(f"Timestamp: {timestamp}, Users: {current_users}, Power Level: {power_level}%")

        # Write the output to the CSV file
        with open(csv_file, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, current_users, power_level])

        # Pause for a second before the next iteration
        time.sleep(1)

except KeyboardInterrupt:
    print("\nSimulation stopped.")
    print(f"Data saved to {csv_file}")
