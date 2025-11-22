import csv
import random
import time
from datetime import datetime
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

def simulate_traffic():
    return random.randint(0, 300)  

def adaptive_threshold(traffic_window):
    if len(traffic_window) < 3:
        return 50  

    traffic_trend = sum(traffic_window[-3:]) / len(traffic_window[-3:])
    
    if traffic_trend < 50:
        return 30  
    elif traffic_trend < 150:
        return 70  
    else:
        return 100  
def determine_base_station_mode(traffic, threshold):
    return "Sleep" if traffic < threshold else "Active"

def calculate_power_level(traffic, mode): 
    if mode == "Sleep":
        return 10  
    else:
        return 50 + (traffic * 0.4)  

csv_file = "base_station_cell_tower_activity.csv"

with open(csv_file, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "Traffic", "Base Station Mode", "Power Level (W)", "Threshold"])

traffic_window = []

data_for_plotting = []

print("Starting Base Station and Cell Tower simulation with adaptive threshold. Press Ctrl+C to stop.")
try:
    while True:
        current_traffic = simulate_traffic()

        traffic_window.append(current_traffic)
        if len(traffic_window) > 10:  
            traffic_window.pop(0)

        threshold = adaptive_threshold(traffic_window)

        base_station_mode = determine_base_station_mode(current_traffic, threshold)

        power_level = calculate_power_level(current_traffic, base_station_mode)

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print(f"Timestamp: {timestamp}, Traffic: {current_traffic}, Base Station Mode: {base_station_mode}, Power Level: {power_level}W, Threshold: {threshold}")

        with open(csv_file, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, current_traffic, base_station_mode, power_level, threshold])

        data_for_plotting.append([timestamp, current_traffic, base_station_mode, power_level, threshold])

        time.sleep(1)

except KeyboardInterrupt:
    print("\nSimulation stopped.")
    print(f"Data saved to {csv_file}")

    df = pd.DataFrame(data_for_plotting, columns=["Timestamp", "Traffic", "Base Station Mode", "Power Level (W)", "Threshold"])

    df['Timestamp'] = pd.to_datetime(df['Timestamp'])
    df.set_index('Timestamp', inplace=True)

    plt.figure(figsize=(14, 7))
    plt.subplot(2, 1, 1)
    sns.lineplot(x=df.index, y='Traffic', data=df, label='Traffic', color='blue')
    sns.lineplot(x=df.index, y='Power Level (W)', data=df, label='Power Level', color='red')
    plt.title("Traffic and Power Level over Time")
    plt.xlabel("Timestamp")
    plt.ylabel("Value")
    plt.legend()
    plt.subplot(2, 1, 2)
    sns.lineplot(x=df.index, y='Threshold', data=df, label='Threshold', color='green')
    sns.scatterplot(x=df.index, y=df['Base Station Mode'].apply(lambda x: 1 if x == "Active" else 0), label="Base Station Mode (1=Active, 0=Sleep)", color='orange')
    plt.title("Base Station Mode and Threshold over Time")
    plt.xlabel("Timestamp")
    plt.ylabel("Mode / Threshold")
    plt.legend()
    plt.tight_layout()
    plt.show()
