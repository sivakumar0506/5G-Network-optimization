import csv
import random
import time

network_slices = {
    'Slice_1': {'demand': 0, 'power_allocated': 0},
    'Slice_2': {'demand': 0, 'power_allocated': 0},
    'Slice_3': {'demand': 0, 'power_allocated': 0},
}

total_available_power = 100 

def update_demand():
    for slice_name in network_slices:
        network_slices[slice_name]['demand'] = random.randint(20, 100)  
def allocate_power():
    total_demand = sum(slice_data['demand'] for slice_data in network_slices.values())
    
    if total_demand == 0:
        return
    
    for slice_name, slice_data in network_slices.items():
        slice_data['power_allocated'] = (slice_data['demand'] / total_demand) * total_available_power

    save_data_to_csv()  

def save_data_to_csv():
    fieldnames = ['slice_name', 'demand', 'power_allocated']
    
    with open('network_slicing_power_allocation.csv', mode='a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        
        if file.tell() == 0:
            writer.writeheader()  

        for slice_name, slice_data in network_slices.items():
            writer.writerow({
                'slice_name': slice_name,
                'demand': slice_data['demand'],
                'power_allocated': slice_data['power_allocated']
            })

while True:
    update_demand()       
    allocate_power()       
    time.sleep(5)          
