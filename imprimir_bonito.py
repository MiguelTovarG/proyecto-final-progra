import csv
import matplotlib.pyplot as plt
import numpy as np

"""
header:
['day_of_week', 'hour', 'vehicle_count', 'average_speed', 'accident_reported', 'weather_condition', 'road_condition']
example row:
[3, 0, 110, 40.0, False, "Clear", "Good"]
"""
hour_labels = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23"]
day_labels = ["Sun","Mon","Tue","Wed","Thu","Fri","Sat"]
              
def print_bar_graph(x,y,title="",x_label="",y_label=""):
    plt.bar(x, y, color = "blue",align="center")
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.show()

def print_two_bar_graphs(x, y, x2, y2, title="", x_label="", y_label="", title2="", x_label2="", y_label2=""):
    # Create 1 row and 2 columns
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

    # Left bar graph
    ax1.bar(x, y, color="blue", align="center")
    ax1.set_title(title)
    ax1.set_xlabel(x_label)
    ax1.set_ylabel(y_label)

    # Right bar graph
    ax2.bar(x2, y2, color="red", align="center")
    ax2.set_title(title2)
    ax2.set_xlabel(x_label2)
    ax2.set_ylabel(y_label2)

    # Prevent overlapping labels and display
    plt.tight_layout()
    plt.show()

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
    for item in header[:30]:
        print(item,end="\t\t")
    print()

    for row in matrix[:30]:
        for value in row:
            print(value,end="\t\t")
        print()


def count_of_values_per_hour(data):
    counts = []
    for hour in range(24):
        counts.append(0)
        for row in data:
            if row[1]==hour:
                counts[hour]+=1

    return counts

def count_of_values_per_weather(data):
    unique_weather_conditions = []
    counts = []
    for num in range(len(data)):
        if data[num][5] not in unique_weather_conditions:
            unique_weather_conditions.append(data[num][5])
    for weather in unique_weather_conditions:
        counts.append(0)
        for row in data:
            if row[5]==weather:
                counts[unique_weather_conditions.index(weather)]+=1
    return [unique_weather_conditions,counts]

def count_of_crashes_per_weather(data):
    unique_weather_conditions = []
    counts = []
    for num in range(len(data)):
        if data[num][5] not in unique_weather_conditions:
            unique_weather_conditions.append(data[num][5])
    for weather in unique_weather_conditions:
        counts.append(0)
        for row in data:
            if row[5]==weather and row[4]:
                counts[unique_weather_conditions.index(weather)]+=1
    return [unique_weather_conditions,counts]

def count_of_values_per_road_condition(data):
    unique_road_conditions = []
    counts = []
    for num in range(len(data)):
        if data[num][6] not in unique_road_conditions:
            unique_road_conditions.append(data[num][6])
    for road in unique_road_conditions:
        counts.append(0)
        for row in data:
            if row[6]==road:
                counts[unique_road_conditions.index(road)]+=1
    return [unique_road_conditions,counts]

def count_of_crashes_per_road_condition(data):
    unique_road_conditions = []
    counts = []
    for num in range(len(data)):
        if data[num][6] not in unique_road_conditions:
            unique_road_conditions.append(data[num][6])
    for weather in unique_road_conditions:
        counts.append(0)
        for row in data:
            if row[6]==weather and row[4]:
                counts[unique_road_conditions.index(weather)]+=1
    return [unique_road_conditions,counts]

def count_values_per_day(data):
    counts = []
    for day in range(7):
        counts.append(0)
        for row in data:
            if row[0]==day:
                counts[day]+=1

    return counts

def count_vehicles_per_hour(data):
    counts = []
    for hour in range(24):
        counts.append(0)
        for row in data:
            if row[1]==hour:
                counts[hour]+=row[2]
    return counts

def count_vehicles_per_day(data):
    counts=[]
    for day in range(7):
        counts.append(0)
        for row in data:
            if row[0]==day:
                counts[day]+=row[2]
    return counts

def avg_vehicles_per_hour(data):
    vehicles = count_vehicles_per_hour(data)
    counts = count_of_values_per_hour(data)
    lista = []
    for n in range(24):
        avg_vehicles=round(vehicles[n]/counts[n])
        lista.append(avg_vehicles)
    return lista

def avg_vehicles_per_day(data):
    vehicles = count_vehicles_per_day(data)
    counts = count_values_per_day(data)
    lista = []
    for n in range(7):
        avg_vehicles_day=round(vehicles[n]/counts[n])
        lista.append(avg_vehicles_day)
    return lista

def accidents_per_day_week(data):
    counts = []
    for day in range(7):
        counts.append(0)
        for row in data:
            if row[0]==day and row[4]==True:
                counts[day]+=1
    return counts

def accidents_per_hour_day(data):
    counts = []
    for hour in range(24):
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

def accident_rate_per_weather(data):
    values=count_of_values_per_weather(data)
    crashes=count_of_crashes_per_weather(data)
    weathers=values[0]
    rates=[]
    for n in range(len(weathers)):
        rate=crashes[1][n]/values[1][n]
        rates.append(round(rate,3))
    return [weathers,rates]

def accident_rate_per_road_condition(data):
    values=count_of_values_per_road_condition(data)
    crashes=count_of_crashes_per_road_condition(data)
    road_conditions=values[0]
    rates=[]
    for n in range(len(road_conditions)):
        rate=crashes[1][n]/values[1][n]
        rates.append(round(rate,3))
    return [road_conditions,rates]

def scatterplot(data):
    traffic=[]
    avg_speed=[]
    for row in data:
        traffic.append(row[2])
        avg_speed.append(row[3])
    plt.scatter(traffic, avg_speed, alpha=0.4)
    plt.xlabel("Vehicle count")
    plt.ylabel("Average speed (km/h)")
    plt.title("Traffic vs Average speed")
    plt.savefig("scatter_traffic_speed.png")
    plt.show()

def show_menu():
    value=int(input('''
                M E N U

1. Show the first 30 rows of the dataset
2. Show average vehicles per hour.
3. Show average vehicles per day of the week 
4. Show the accident analysis
5. Show accident rate per weather
6. Show accident rate per road condition 
7. Show scatterplot of traffic vs speed

    '''))
    return value

def main():
    almost_dataset=read_dataset()
    header=almost_dataset[0]
    data=convert_variables(almost_dataset[1:])
    
    pick=show_menu()
    avg_vehicles_ph=avg_vehicles_per_hour(data)
    avg_vehicles_pd=avg_vehicles_per_day(data)
    accident_an=accidents_analysis(data)
    rate_weather=accident_rate_per_weather(data)
    rate_road_conditions=accident_rate_per_road_condition(data)
    if pick==1:
        print("\nHere's the first 30 rows in the database:\n")
        print_matrix(header,data)
    elif pick==2:
        print("\nAverage vehicle count recorded during each hour of the day:\n")
        total = 0
        for i in avg_vehicles_ph:
            total+=i
        for n in range(len(hour_labels)):
            print(f"{hour_labels[n]}:\t{avg_vehicles_ph[n]} vehicles")
        print_bar_graph(hour_labels,avg_vehicles_ph,"Average vehicle count per hour","Hour of the day","Vehicle count")

    elif pick==3:
    
        print("\nAverage vehicle count recorded during each day of the week:\n")
        total = 0
        for i in avg_vehicles_pd:
            total+=i
        for n in range(len(day_labels)):
            print(f"{day_labels[n]}:\t\t{avg_vehicles_pd[n]} vehicles")
        print_bar_graph(day_labels,avg_vehicles_pd,"Average vehicle count per day","Day of the week","Vehicle count")
    
    elif pick==4:

        print("\nAccidents recorded per day of the week and per hour of the day:\n")
        total = 0
        print("\nAccidents recorded per day of the week:\n")

        for n in range(len(day_labels)):
            print(f"{day_labels[n]}:\t{accident_an[0][n]} accidents")
        print("\nAccidents recorded per hour of the day:\n")
        for n in range(len(hour_labels)):
            print(f"{hour_labels[n]}:\t{accident_an[1][n]} accidents")
        print_two_bar_graphs(hour_labels,accident_an[1],day_labels,accident_an[0],"Accidents per hour","Hour of the day","Number of accidents","Accidents per day","Day of the week","Number of accidents")
        
    elif pick==5:

        print("\nAccident rate per weather condition:\n")
        for n in range(len(rate_weather[0])):
            print(f"{rate_weather[0][n]}: {rate_weather[1][n]} accidents per vehicle")

    elif pick==6:
            print("\nAccident rate per road condition:\n")
            for n in range(len(rate_road_conditions[0])):
                print(f"{rate_road_conditions[0][n]}: {rate_road_conditions[1][n]} accidents per vehicle")

    elif pick==7:
        print("\nScatterplot of traffic vs speed:\n")
        scatterplot_traffic_speed=scatterplot(data)
        print(scatterplot_traffic_speed)
        
        
main()