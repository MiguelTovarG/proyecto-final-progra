import csv
import matplotlib.pyplot as plt

# Labels used in the prints and graphs. The position in each list is the
# number used in the dataset (for example, day 0 is "Mon").
hour_labels = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23"]
day_labels = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]


#functions for reading and preparing the data

def read_dataset():
    """Opens the CSV file and returns all its rows as a list of lists."""
    with open("Original_dataset.csv", "r") as dataset:
        reader= csv.reader(dataset)
        matrix=[]
        # At this point every value is still text
        for row in reader:
            matrix.append(row)
    return matrix

def convert_variables(matrix):
    """Converts the text from the CSV into numbers, and the accident column into True or False."""
    for row in range(len(matrix)):
        for column in range(len(matrix[row])):
            # Day, hour and vehicle count are whole numbers
            if  column==0 or column==1 or column==2:
                matrix[row][column]=int(matrix[row][column])
            # Speed has decimals
            elif column==3:
                matrix[row][column]=float(matrix[row][column])
            # Accident column: anything that is not 0 counts as an accident
            elif column==4:
                if matrix[row][column]=="0":
                    matrix[row][column]=False
                else:
                    matrix[row][column]=True
    return matrix


#functions for asking the user

def ask_int(text, low, high):
    """Asks for a whole number and keeps asking until the answer is inside the range."""
    while True:
        answer=input(text)
        # isdigit() also rejects letters and negative numbers
        if answer.isdigit() and int(answer)>=low and int(answer)<=high:
            return int(answer)
        print(f"Please type a whole number from {low} to {high}.")

def ask_float(text):
    """Same as ask_int, but for numbers with decimals. The number has to be bigger than 0."""
    while True:
        answer=input(text)
        # float() gives an error if the text has letters, so we catch it here
        try:
            value=float(answer)
            if value>0:
                return value
        except ValueError:
            pass
        print("Please type a number bigger than 0.")


#functions for printing

def print_matrix(header,matrix):
    """Prints the header and the first 30 rows of the matrix, separated by tabs."""
    for item in header[:30]:
        print(item,end="\t\t")
    print()

    # Only 30 rows so the terminal doesn't get too full
    for row in matrix[:30]:
        for value in row:
            print(value,end="\t\t")
        print()


#functions for counting records

def count_of_values_per_hour(data):
    """Counts how many records there are for each hour of the day."""
    counts = []
    # One counter per hour; the position in the list is the hour
    for hour in range(24):
        counts.append(0)
        for row in data:
            if row[1]==hour:
                counts[hour]+=1

    return counts

def count_values_per_day(data):
    """Counts how many records there are for each day of the week."""
    counts = []
    for day in range(7):
        counts.append(0)
        for row in data:
            if row[0]==day:
                counts[day]+=1

    return counts

def count_of_values_per_column(data, column):
    """Finds every different value in a column and counts how many rows have it.
    We use it for the weather (column 5) and road condition (column 6)."""
    unique_values = []
    counts = []
    # Save each value the first time it appears
    for row in data:
        if row[column] not in unique_values:
            unique_values.append(row[column])
            counts.append(0)
    # Each count is in the same position as its value in the other list
    for row in data:
        for n in range(len(unique_values)):
            if row[column]==unique_values[n]:
                counts[n]+=1
    return [unique_values,counts]


#functions for counting vehicles and speed

def count_vehicles_per_hour(data):
    """Adds up all the vehicles recorded in each hour of the day."""
    counts = []
    for hour in range(24):
        counts.append(0)
        for row in data:
            if row[1]==hour:
                counts[hour]+=row[2]
    return counts

def count_vehicles_per_day(data):
    """Adds up all the vehicles recorded in each day of the week."""
    counts=[]
    for day in range(7):
        counts.append(0)
        for row in data:
            if row[0]==day:
                counts[day]+=row[2]
    return counts

def sum_speed_per_hour(data):
    """Adds up all the speeds of each hour. It is used later to get the average speed."""
    sums = []
    for hour in range(24):
        sums.append(0)
        for row in data:
            if row[1]==hour:
                sums[hour]+=row[3]
    return sums


#functions for getting averages

def avg_vehicles_per_hour(data):
    """Calculates the average vehicles per hour: total vehicles divided by the number of records of that hour."""
    vehicles = count_vehicles_per_hour(data)
    counts = count_of_values_per_hour(data)
    lista = []
    for n in range(24):
        # Rounded because there are no half vehicles
        avg_vehicles=round(vehicles[n]/counts[n])
        lista.append(avg_vehicles)
    return lista

def avg_vehicles_per_day(data):
    """Calculates the average vehicles per day of the week."""
    vehicles = count_vehicles_per_day(data)
    counts = count_values_per_day(data)
    lista = []
    for n in range(7):
        avg_vehicles_day=round(vehicles[n]/counts[n])
        lista.append(avg_vehicles_day)
    return lista

def avg_speed_per_hour(data):
    """Calculates the average speed of each hour, rounded to 2 decimals."""
    speeds = sum_speed_per_hour(data)
    counts = count_of_values_per_hour(data)
    lista = []
    for n in range(24):
        avg_speed=round(speeds[n]/counts[n],2)
        lista.append(avg_speed)
    return lista


#functions for counting accidents

def accidents_per_day_week(data):
    """Counts the accidents recorded on each day of the week."""
    counts = []
    for day in range(7):
        counts.append(0)
        for row in data:
            if row[0]==day and row[4]==True:
                counts[day]+=1
    return counts

def accidents_per_hour_day(data):
    """Counts the accidents recorded in each hour of the day."""
    counts = []
    for hour in range(24):
        counts.append(0)
        for row in data:
            if row[1]==hour and row[4]==True:
                counts[hour]+=1
    return counts

def accidents_analysis(data):
    """Returns both accident lists together: first per day, then per hour."""
    return [accidents_per_day_week(data),accidents_per_hour_day(data)]

def count_of_crashes_per_column(data, column):
    """Works like count_of_values_per_column, but only counts the rows that had an accident."""
    # Uses the same unique values so both lists keep the same order
    values = count_of_values_per_column(data, column)
    unique_values = values[0]
    counts = []
    for n in range(len(unique_values)):
        counts.append(0)
    for row in data:
        # Rows without an accident are skipped
        if row[4]:
            for n in range(len(unique_values)):
                if row[column]==unique_values[n]:
                    counts[n]+=1
    return [unique_values,counts]


#functions for getting rates

def accident_rate_per_column(data, column):
    """Calculates the accident rate of every value in a column (accidents divided by records)."""
    values=count_of_values_per_column(data, column)
    crashes=count_of_crashes_per_column(data, column)
    names=values[0]
    rates=[]
    for n in range(len(names)):
        rate=crashes[1][n]/values[1][n]
        # 3 decimals are enough
        rates.append(round(rate,3))
    return [names,rates]


#functions for graphing

def print_bar_graph(x,y,title="",x_label="",y_label=""):
    """Shows a blue bar graph with a title and labels for both axes."""
    plt.bar(x, y, color = "blue",align="center")
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.show()

def print_two_bar_graphs(x, y, x2, y2, title="", x_label="", y_label="", title2="", x_label2="", y_label2=""):
    """Shows two bar graphs side by side: blue on the left and red on the right."""
    # 1 row with 2 graphs
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    ax1.bar(x, y, color="blue", align="center")
    ax1.set_title(title)
    ax1.set_xlabel(x_label)
    ax1.set_ylabel(y_label)
    ax2.bar(x2, y2, color="red", align="center")
    ax2.set_title(title2)
    ax2.set_xlabel(x_label2)
    ax2.set_ylabel(y_label2)
    # Adjusts the spacing so the titles and labels don't overlap
    plt.tight_layout()
    plt.show()

def scatterplot(data):
    """Shows a scatterplot of traffic vs average speed and saves it as a PNG image."""
    traffic=[]
    avg_speed=[]
    for row in data:
        traffic.append(row[2])
        avg_speed.append(row[3])
    # alpha makes the dots transparent, so the areas with more dots look darker
    plt.scatter(traffic, avg_speed, alpha=0.4)
    plt.xlabel("Vehicle count")
    plt.ylabel("Average speed (km/h)")
    plt.title("Traffic vs Average speed")
    # The graph is saved before show(), because show() clears it
    plt.savefig("scatter_traffic_speed.png")
    plt.show()


#functions for predicting risk

def get_median(values):
    """Returns the median (the value in the middle) of a list."""
    sorted_vals= sorted(values)
    n = len(sorted_vals)
    mid=n//2
    # If the list has an even length, there are two values in the middle,
    # so we take their average
    if n % 2 == 0:
        return (sorted_vals[mid-1] + sorted_vals[mid]) / 2
    else:
        return sorted_vals[mid]

def calc_risk_stats(data):
    """Calculates everything the risk prediction needs: the normal accident rate,
    the medians, and how much the risk changes depending on the day, hour,
    weather, road, traffic and speed."""
    total_accidents=0
    vehicles_list=[]
    speeds_list=[]
    for row in data:
        vehicles_list.append(row[2])
        speeds_list.append(row[3])
        if row[4]==True:
            total_accidents+=1

    # The baseline is the accident rate of the whole dataset
    baseline = total_accidents / len(data)
    med_vehicles = get_median(vehicles_list)
    med_speed = get_median(speeds_list)

    # A multiplier above 1 means more accidents than normal, and below 1 means fewer
    day_mult = {}
    hour_mult = {}
    weather_mult = {}
    road_mult = {}

    day_counts = count_values_per_day(data)
    day_accidents = accidents_per_day_week(data)
    for d in range(7):
        if day_counts[d] > 0:
            day_mult[d] = (day_accidents[d]/day_counts[d]) / baseline
        # If there are no records, the multiplier stays neutral
        else:
            day_mult[d] = 1.0

    hour_counts = count_of_values_per_hour(data)
    hour_accidents = accidents_per_hour_day(data)
    for h in range(24):
        if hour_counts[h] > 0:
            hour_mult[h] = (hour_accidents[h]/hour_counts[h]) / baseline
        else:
            hour_mult[h] = 1.0

    # Weather is column 5 and road is column 6; the same steps work for both
    for col, target_dict in [(5, weather_mult), (6, road_mult)]:
        values = count_of_values_per_column(data, col)
        crashes = count_of_crashes_per_column(data, col)
        for n in range(len(values[0])):
            # Lowercase so it matches what the user picks
            name = values[0][n].strip().lower()
            target_dict[name] = (crashes[1][n]/values[1][n])/baseline

    veh_mult = {"above": 1.0, "below": 1.0}
    spd_mult = {"above": 1.0, "below": 1.0}

    # Traffic and speed are split into two groups: above and below the median
    for group in ["above", "below"]:
        c_v, acc_v = 0, 0
        c_s, acc_s = 0, 0
        for row in data:
            if (row[2] >= med_vehicles and group=="above") or (row[2] < med_vehicles and group=="below"):
                c_v+=1
                if row[4]:
                    acc_v+=1
            if (row[3] >= med_speed and group=="above") or (row[3] < med_speed and group=="below"):
                c_s+=1
                if row[4]:
                    acc_s+=1
        if c_v > 0:
            veh_mult[group] = (acc_v/c_v)/baseline
        if c_s > 0:
            spd_mult[group] = (acc_s/c_s)/baseline

    return [baseline, med_vehicles, med_speed, day_mult, hour_mult, veh_mult, spd_mult, weather_mult, road_mult]

def get_risk_level(stats, day, hour, vehicles, speed, weather, road):
    """Combines all the multipliers of a situation and classifies its risk as LOW, MEDIUM or HIGH."""
    baseline = stats[0]
    # Check which side of the median the values are on
    if vehicles >= stats[1]:
        v_key="above"
    else:
        v_key="below"

    if speed >= stats[2]:
        s_key = "above"
    else:
        s_key = "below"

    w_clean = weather.strip().lower()
    r_clean = road.strip().lower()

    # If a value is not found, it counts as 1 so it doesn't change the score
    d_m = stats[3][day] if day in stats[3] else 1.0
    h_m = stats[4][hour] if hour in stats[4] else 1.0
    w_m = stats[7][w_clean] if w_clean in stats[7] else 1.0
    r_m = stats[8][r_clean] if r_clean in stats[8] else 1.0

    # Start with the normal rate and multiply it by every factor
    score = baseline * d_m * h_m * stats[5][v_key] * stats[6][s_key] * w_m * r_m

    # The limits are 0.8 and 1.5 times the normal rate
    if score < baseline * 0.8:
        return "LOW"
    elif score < baseline * 1.5:
        return "MEDIUM"
    else:
        return "HIGH"

def export_predictions_csv(header, data):
    """Creates a new CSV file with the risk level of every row, then prints the first 30 rows."""
    stats = calc_risk_stats(data)
    new_header = header + ["risk_level"]
    new_data=[]

    with open("Dataset_with_predictions.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(new_header)
        for row in data:
            risk = get_risk_level(stats,row[0],row[1],row[2],row[3],row[5],row[6])
            # Back to 0 and 1 so it matches the original file
            if row[4]:
                accident=1
            else:
                accident=0
            new_row = [row[0],row[1],row[2],row[3],accident,row[5],row[6],risk]
            new_data.append(new_row)
            writer.writerow(new_row)

    print("\nDone. Saved new file as csv\nFirst 30 rows of the new dataset:\n")
    print_matrix(new_header, new_data)


#menu and main program

def show_menu():
    """Prints the menu and returns the option the user picked."""
    print('''
                M E N U

1. Show the first 30 rows of the dataset
2. Show average vehicles per hour.
3. Show average vehicles per day of the week
4. Show the accident analysis
5. Show accident rate per weather
6. Show accident rate per road condition
7. Show scatterplot of traffic vs speed
8. Show average speed per hour
9. Predict accident risk
10. Make a new csv with the risk predictions
0. Exit
''')
    return ask_int("Pick an option: ", 0, 10)

def main():
    """Loads the data once and keeps showing the menu until the user picks 0."""
    print("""
This program reads a traffic dataset, analyzes it, and predicts the accident risk of a situation. The goal is to find which
conditions (day, hour, traffic, speed, weather and road) are related to more accidents, so better decisions can be made to reduce them.
        """)
    almost_dataset=read_dataset()
    header=almost_dataset[0]
    # data has every row except the header, already converted
    data=convert_variables(almost_dataset[1:])

    while True:
        pick=show_menu()

        if pick==0:
            print("\nBye!")
            break

        elif pick==1:

            print("\nHere's the first 30 rows in the database:\n")
            print_matrix(header,data)

        elif pick==2:

            avg_vehicles_ph=avg_vehicles_per_hour(data)
            print("\nAverage vehicle count recorded during each hour of the day:\n")
            for n in range(len(hour_labels)):
                print(f"{hour_labels[n]}:\t{avg_vehicles_ph[n]} vehicles")
            print_bar_graph(hour_labels,avg_vehicles_ph,"Average vehicle count per hour","Hour of the day","Vehicle count")

        elif pick==3:

            avg_vehicles_pd=avg_vehicles_per_day(data)
            print("\nAverage vehicle count recorded during each day of the week:\n")
            for n in range(len(day_labels)):
                print(f"{day_labels[n]}:\t\t{avg_vehicles_pd[n]} vehicles")
            print_bar_graph(day_labels,avg_vehicles_pd,"Average vehicle count per day","Day of the week","Vehicle count")

        elif pick==4:

            accident_an=accidents_analysis(data)
            print("\nAccidents recorded per day of the week:\n")
            for n in range(len(day_labels)):
                print(f"{day_labels[n]}:\t{accident_an[0][n]} accidents")
            print("\nAccidents recorded per hour of the day:\n")
            for n in range(len(hour_labels)):
                print(f"{hour_labels[n]}:\t{accident_an[1][n]} accidents")
            print_two_bar_graphs(hour_labels,accident_an[1],day_labels,accident_an[0],"Accidents per hour","Hour of the day","Number of accidents","Accidents per day","Day of the week","Number of accidents")

        elif pick==5:

            rate_weather=accident_rate_per_column(data,5)
            print("\nAccident rate per weather condition:\n")
            for n in range(len(rate_weather[0])):
                print(f"{rate_weather[0][n]}: {rate_weather[1][n]} accidents per record")

        elif pick==6:

            rate_road_conditions=accident_rate_per_column(data,6)
            print("\nAccident rate per road condition:\n")
            for n in range(len(rate_road_conditions[0])):
                print(f"{rate_road_conditions[0][n]}: {rate_road_conditions[1][n]} accidents per record")

        elif pick==7:

            print("\nScatterplot of traffic vs speed:\n")
            scatterplot(data)

        elif pick==8:

            avg_speed_ph=avg_speed_per_hour(data)
            print("\nAverage speed recorded during each hour of the day:\n")
            for n in range(len(hour_labels)):
                print(f"{hour_labels[n]}:\t{avg_speed_ph[n]} km/h")
            print_bar_graph(hour_labels,avg_speed_ph,"Average speed per hour","Hour of the day","Average speed (km/h)")

        elif pick==9:

            stats = calc_risk_stats(data)
            # Minus 1 because the dataset starts at 0 for Monday
            day=ask_int("\nDay of week \n1. Monday \n2. Tuesday \n3. Wednesday \n4. Thursday \n5. Friday \n6. Saturday \n7. Sunday:\n ",1,7)-1
            hour=ask_int("\nHour of day (0-23): ",0,23)
            vehicles=ask_int("\nVehicle count: ",0,100000)
            speed=ask_float("\nAverage speed (km/h): ")
            # Change the menu numbers into the names used in the dataset
            weather=ask_int("\nWeather condition \n1. Clear \n2. Rain \n3. Heavy rain\n ",1,3)
            if weather==1:
                weather="Clear"
            elif weather==2:
                weather="Rain"
            elif weather==3:
                weather="Heavy rain"

            road=ask_int("Road condition \n1. Good \n2. Poor \n3. Wet\n ",1,3)
            if road==1:
                road="Good"
            elif road==2:
                road="Poor"
            elif road==3:
                road="Wet"

            risk = get_risk_level(stats, day, hour, vehicles, speed, weather, road)
            print(f"\nPredicted accident risk: {risk}")

        elif pick==10:

            export_predictions_csv(header, data)

main()
