import csv
"""
header:
['day_of_week', 'hour', 'vehicle_count', 'average_speed', 'accident_reported', 'weather_condition', 'road_condition']
example row:
['3', '0', '110', '40.0', '0', 'Clear', 'Good']
"""
#Funcion para leer el Dataset y meterlo en la matriz 
def read_dataset():
    with open("Original_dataset.csv", "r") as dataset:
        reader= csv.reader(dataset)
        matrix=[]
        for row in reader:
            matrix.append(row)
    return matrix

def convert_variables(matrix):
    for row in range(len(matrix)):
        for column in range(len(matrix[row])):
            if  column==0 or column==1 or column==2:
                matrix[row][column]=int(matrix[row][column])
            elif column==3:
                matrix[row][column]=float(matrix[row][column])
            elif column==4:
                if matrix[row][column]=="0":
                    matrix[row][column]=False
                else:
                    matrix[row][column]=True
    return matrix

def print_matrix(header,matrix):
    print(header)
    for row in matrix[:30]:
        for value in row:
            print(value,end="\t\t")
        print()

def show_menu():
    value=int(input('''
MENU
1. Show the first 30 rows of the dataset
2. Show average vehicles per hour.
    
    '''))
    return value

def count_of_values_per_hour(data):
    counts = []
    for hour in range(0,23):
        counts.append(0)
        for row in data:
            if row[1]==hour:
                counts[hour]+=1

    return counts

def count_vehicles_per_hour(data):
    counts = []
    for hour in range(0,24):
        counts.append(0)
        for row in data:
            if row[1]==hour:
                counts[hour]+=row[2]

    return counts

def avg_vehicles_per_hour(data):
    '''For each line in the entire database, add all the vehicle_count values that are in a given hour of the day, and divide this total by the count of those lines.

    Then, the Python calculates the average vehicles per day of the week with this algorithm:

    For each line in the entire database, add all the vehicle_count values that are in a given day of the week, and divide this total by the count of those lines.
    '''
    vehicles = count_vehicles_per_hour(data)
    counts = count_of_values_per_hour(data)
    lista = []
    for n in range(24):
        lista.append(vehicles[n-1]/counts[n-1])
    return lista

def average_speed_hour(matrix):
    seconds = []
    avg_speeds =[]
    for hour in range(0,24):
        seconds.append(0)
        for row in range(0,len(matrix)):
            speed = float(matrix[row][3])
            speed_seconds = (1/speed) * 3600
            distance = 1
            time = distance/speed_seconds
            seconds[hour]+=time
        
    return seconds


    
    

    







def main():
    almost_dataset=read_dataset()
    header=almost_dataset[0]
    data=convert_variables(almost_dataset[1:])
    pick=show_menu()
    avg_vehicles_ph=avg_vehicles_per_hour(data)
    if pick==1:
        print_matrix(header,data)
    elif pick==2:
        print(avg_vehicles_ph)
        
        
main()
