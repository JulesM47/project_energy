import csv



# List of file paths for the CSV files to merge
file_paths = ['Mor/Mobility_demand_no_tourist_Mor.csv', 'Meain/Mobility_demand_no_tourist_Meain.csv', 'Oirr/Mobility_demand_no_tourist_Oirr.csv']

# List to store the data from each CSV file
all_data = []

# Read data from each CSV file and append to all_data
for file_path in file_paths:
    with open(file_path, 'r', newline='') as csvfile:
        csv_reader = csv.reader(csvfile)
        file_data = list(csv_reader)
        all_data.append(file_data)

# Transpose the data from each file to merge columns
merged_data = zip(*all_data)

# File path to write the merged CSV data
output_file_path = 'exemple.csv'

# Write the merged data into a new CSV file without overwriting
with open(output_file_path, 'a', newline='') as csvfile:
    csv_writer = csv.writer(csvfile)
    csv_writer.writerows(merged_data)
# =======================================