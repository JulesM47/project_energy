import csv

def merge_csv_columns(file1, file2, file3, output_file):
    # Read data from the first file
    with open(file1, 'r', newline='') as f1:
        reader1 = csv.reader(f1)
        data1 = list(reader1)

    # Read data from the second file
    with open(file2, 'r', newline='') as f2:
        reader2 = csv.reader(f2)
        data2 = list(reader2)

    # Read data from the third file
    with open(file3, 'r', newline='') as f3:
        reader3 = csv.reader(f3)
        data3 = list(reader3)

    # Combine columns from all files
    combined_data = []
    for row1, row2, row3 in zip(data1, data2, data3):
        combined_row = row1 + row2 + row3
        combined_data.append(combined_row)

    # Write the combined data to the output file
    with open(output_file, 'w', newline='') as out_file:
        writer = csv.writer(out_file)
        writer.writerows(combined_data)

# Example usage
merge_csv_columns('Mor/Mobility_demand_tourist_Mor.csv', 'Meain/Mobility_demand_no_tourist_Meain.csv', 'Oirr/Mobility_demand_no_tourist_Oirr.csv',
                  'Demand_MOBILITY.csv')
merge_csv_columns('Mor/Mobility_demand_tourist_Mor.csv', 'Meain/Mobility_demand_no_tourist_Meain.csv', 'Oirr/Mobility_demand_no_tourist_Oirr.csv',
                  '../../../data/Demand_MPL.csv')