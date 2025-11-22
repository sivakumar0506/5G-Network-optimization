import os
import pandas as pd

file_path = 'simulated_data.csv'

if os.path.exists(file_path):
    try:
        df = pd.read_csv(file_path)
        print("CSV data loaded successfully.")

        if df.empty:
            print(f"The file {file_path} is empty.")
        else:
            total_servers = 8
            energy_per_server = 100
            max_energy_threshold = 600

            def manage_servers_by_energy(energy_usage, energy_threshold=max_energy_threshold):
                if energy_usage > energy_threshold:
                    required_servers = total_servers
                else:
                    required_servers = energy_usage // energy_per_server
                    required_servers = max(1, required_servers)
                return required_servers

            def calculate_energy_saved(row, required_servers):
                total_energy_usage_before = total_servers * energy_per_server
                total_energy_usage_after = required_servers * energy_per_server
                energy_saved = total_energy_usage_before - total_energy_usage_after
                return energy_saved

            df['required_servers'] = df['energy_usage'].apply(manage_servers_by_energy)
            df['energy_saved'] = df.apply(lambda row: calculate_energy_saved(row, row['required_servers']), axis=1)

            df.to_csv('optimized_server_usage.csv', index=False)

            print(df)

    except pd.errors.EmptyDataError:
        print(f"The file {file_path} is empty or contains invalid data.")
    except Exception as e:
        print(f"An error occurred: {e}")
else:
    print(f"The file {file_path} does not exist.")
