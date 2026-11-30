import csv
"""
header:
['day_of_week', 'hour', 'vehicle_count', 'average_speed', 'accident_reported', 'weather_condition', 'road_condition']
example row:
['3', '0', '110', '40.0', True, 'Clear', 'Good']
"""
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
5. Show the count of accidents recorded during the same hour of any given day, and during each day of any given week.
    
    '''))
    return value

def count_of_values_per_hour(data):
    counts = []
    for hour in range(0,24):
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
        avg_vehicles=round(vehicles[n-1]/counts[n-1])
        lista.append(avg_vehicles)
    return lista

def accidents_per_day_week(data):
    counts = []
    for day in range(0,8):
        counts.append(0)
        for row in data:
            if row[0]==day and row[4]==True:
                counts[day]+=1
    return counts

def accidents_per_hour_day(data):
    counts = []
    for hour in range(0,24):
        counts.append(0)
        for row in data:
            if row[1]==hour and row[4]==True:
                counts[hour]+=1
    return counts

def accidents_analysis(data):
    '''

    Then, calculate the accidents per day of the week and per hour of the day with this algorithm.

    For each line, if an accident is recorded, sum +1 to the counter of its respective hour_of_day and day_of_week.

    '''
    return [accidents_per_day_week(data),accidents_per_hour_day(data)]



def main():
    almost_dataset=read_dataset()
    header=almost_dataset[0]
    data=convert_variables(almost_dataset[1:])
    pick=show_menu()
    if pick==1:
        print_matrix(header,data)
    elif pick==2:
        print(avg_vehicles_per_hour(data))
    elif pick==5:
        print(accidents_analysis(data))
        
        
main()