import time
import csv
import random

def calculate_cpu_utilization(energy_usage):
    max_energy_usage = 500  
    cpu_utilization = (energy_usage / max_energy_usage) * 100
    return cpu_utilization

def manage_server_load(server_utilizations):
    total_servers = len(server_utilizations)
    average_utilization = sum(server_utilizations) / total_servers
    
    if average_utilization == 0:
        average_utilization = 10  
    
    server_utilizations = [average_utilization for _ in range(total_servers)]
    print(f"All servers balanced to {average_utilization}% utilization.")
    
    return server_utilizations

servers = [f"Server {i+1}" for i in range(20)]
server_utilizations = [30 for _ in range(20)]  

csv_file = "server_utilizations.csv"
header = ["Time", "Server Name", "CPU Utilization", "Energy Usage"]

def clear_and_write_header():
    with open(csv_file, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
    print(f"CSV file cleared and header written: {csv_file}")

clear_and_write_header()

try:
    while True:
        energy_usages = [random.randint(0, 500) for _ in range(20)]
        
        server_utilizations = [calculate_cpu_utilization(energy_usage) for energy_usage in energy_usages]
        
        server_utilizations = manage_server_load(server_utilizations)

        with open(csv_file, mode="w", newline="") as file:
            writer = csv.writer(file)
            for server, utilization, energy_usage in zip(servers, server_utilizations, energy_usages):
                writer.writerow([time.strftime("%Y-%m-%d %H:%M:%S"), server, utilization, energy_usage])

        time.sleep(2)

except KeyboardInterrupt:
    print("Monitoring stopped. Data logged in", csv_file)
