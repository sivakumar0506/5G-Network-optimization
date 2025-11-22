import csv
import random
import time

network_slices = {
    'Slice_1': {'traffic_load': 0, 'offload_to_edge': 0},
    'Slice_2': {'traffic_load': 0, 'offload_to_edge': 0},
    'Slice_3': {'traffic_load': 0, 'offload_to_edge': 0},
}

edge_devices = {
    'Edge_Device_1': {'offloaded_traffic': 0},
    'Edge_Device_2': {'offloaded_traffic': 0}
}

def update_traffic_load():
    for slice_name in network_slices:
        network_slices[slice_name]['traffic_load'] = random.randint(0, 100)

def offload_traffic():
    for slice_name, slice_data in network_slices.items():
        traffic_load = slice_data['traffic_load']
        
        if traffic_load > 70:
            offload_percentage = 0.30
            offloaded_traffic = traffic_load * offload_percentage
            slice_data['offload_to_edge'] = offloaded_traffic
            
            target_edge_device = random.choice(list(edge_devices.keys()))
            edge_devices[target_edge_device]['offloaded_traffic'] += offloaded_traffic
        else:
            slice_data['offload_to_edge'] = 0

    save_data_to_csv()

def save_data_to_csv():
    fieldnames = ['slice_name', 'traffic_load', 'offload_to_edge', 'edge_device', 'offloaded_traffic']
    
    with open('traffic_offload_and_edge_computing.csv', mode='a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if file.tell() == 0:
            writer.writeheader()

        for slice_name, slice_data in network_slices.items():
            for edge_device, edge_data in edge_devices.items():
                writer.writerow({
                    'slice_name': slice_name,
                    'traffic_load': slice_data['traffic_load'],
                    'offload_to_edge': slice_data['offload_to_edge'],
                    'edge_device': edge_device,
                    'offloaded_traffic': edge_data['offloaded_traffic']
                })

while True:
    update_traffic_load()  
    offload_traffic()  
    time.sleep(5) 
