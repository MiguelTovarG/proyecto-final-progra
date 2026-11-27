'''
header:
['day_of_week', 'hour', 'vehicle_count', 'average_speed', 'accident_reported', 'weather_condition', 'road_condition']
example row:
['3', '0', '110', '40.0', '0', 'Clear', 'Good']
'''
import csv
with open ("Original-Dataset.csv","r") as dataset:
    reader = csv.reader(dataset)
    matriz = []
    for row in reader in range(0,2):
        matriz.append(row)
    header = matriz.pop(0)
    print(matriz[0])
    pass

