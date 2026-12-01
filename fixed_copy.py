import csv    
import matplotlib.pyplot as plt    

"""
header:
['day_of_week', 'hour', 'vehicle_count', 'average_speed', 'accident_reported', 'weather_condition', 'road_condition']
example row:
[3, 0, 110, 40.0, False, "Clear", "Good"]
"""
hour_labels = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23"]
day_labels = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]


#functions for reading and preparing the data

def read_dataset():
    """abre el csv y regresa cada fila como una lista"""
    with open("Original_dataset.csv", "r") as dataset:
        reader= csv.reader(dataset)
        matrix=[]
        # por ahora todo llega como texto
        for row in reader:
            matrix.append(row)
    return matrix

def convert_variables(matrix):
    """Convierte el texto del csv en números y en valores true o false."""
    for row in range(len(matrix)):
        for column in range(len(matrix[row])):
            # día, hora y vehículos son números enteros
            if  column==0 or column==1 or column==2:
                matrix[row][column]=int(matrix[row][column])
            # la velocidad tiene decimales
            elif column==3:
                matrix[row][column]=float(matrix[row][column])
            # columna de accidente, todo lo que no sea 0 cuenta como accidente
            elif column==4:
                if matrix[row][column]=="0":
                    matrix[row][column]=False
                else:
                    matrix[row][column]=True
    return matrix


#functions for asking the user

def ask_int(text, low, high):
    """Keeps asking until the user types a whole number inside the range"""
    while True:
        answer=input(text)
        # isdigit also blocks letters and negative numbers
        if answer.isdigit() and int(answer)>=low and int(answer)<=high:
            return int(answer)
        print(f"Please type a whole number from {low} to {high}.")

def ask_float(text):
    """same idea but for numbers with decimals, has to be more than 0."""
    while True:
        answer=input(text)
        # float crashes with letters so we catch that here
        try:
            value=float(answer)
            if value>0:
                return value
        except ValueError:
            pass
        print("Please type a number bigger than 0.")


#functions for printing

def print_matrix(header,matrix):
    """Imprime el header y las primeras 30 filas, separadas por tabs"""
    for item in header[:30]:
        print(item,end="\t\t")
    print()

    # solo 30 filas para no llenar la terminal
    for row in matrix[:30]:
        for value in row:
            print(value,end="\t\t")
        print()


#functions for counting records

def count_of_values_per_hour(data):
    """cuenta cuántos registros hay en cada hora del día"""
    counts = []
    # un contador por hora, la posición en la lista es la hora
    for hour in range(24):
        counts.append(0)
        for row in data:
            if row[1]==hour:
                counts[hour]+=1

    return counts

def count_values_per_day(data):
    """Igual que el de las horas pero para los 7 días."""
    counts = []
    for day in range(7):
        counts.append(0)
        for row in data:
            if row[0]==day:
                counts[day]+=1

    return counts

def count_of_values_per_column(data, column):
    """Finds every different value in a column and counts how many rows have it. works for weather and road"""
    unique_values = []
    counts = []
    # save each value the first time it shows up
    for row in data:
        if row[column] not in unique_values:
            unique_values.append(row[column])
            counts.append(0)
    # each count lines up with its value, same position in both lists
    for row in data:
        for n in range(len(unique_values)):
            if row[column]==unique_values[n]:
                counts[n]+=1
    return [unique_values,counts]


#functions for counting vehicles and speed

def count_vehicles_per_hour(data):
    """suma todos los vehículos que pasaron en cada hora"""
    counts = []
    for hour in range(24):
        counts.append(0)
        for row in data:
            if row[1]==hour:
                counts[hour]+=row[2]
    return counts

def count_vehicles_per_day(data):
    """Total de vehículos de cada día de la semana."""
    counts=[]
    for day in range(7):
        counts.append(0)
        for row in data:
            if row[0]==day:
                counts[day]+=row[2]
    return counts

def sum_speed_per_hour(data):
    """suma todas las velocidades de cada hora, luego se usa para el promedio"""
    sums = []
    for hour in range(24):
        sums.append(0)
        for row in data:
            if row[1]==hour:
                sums[hour]+=row[3]
    return sums


#functions for getting averages

def avg_vehicles_per_hour(data):
    """Promedio de vehículos por hora, el total entre cuántos registros tiene esa hora."""
    vehicles = count_vehicles_per_hour(data)
    counts = count_of_values_per_hour(data)
    lista = []
    for n in range(24):
        # redondeado para que sea un número entero de carros
        avg_vehicles=round(vehicles[n]/counts[n])
        lista.append(avg_vehicles)
    return lista

def avg_vehicles_per_day(data):
    """lo mismo pero por día"""
    vehicles = count_vehicles_per_day(data)
    counts = count_values_per_day(data)
    lista = []
    for n in range(7):
        avg_vehicles_day=round(vehicles[n]/counts[n])
        lista.append(avg_vehicles_day)
    return lista

def avg_speed_per_hour(data):
    """Average speed for each hour of the day, rounded to 2 decimals"""
    speeds = sum_speed_per_hour(data)
    counts = count_of_values_per_hour(data)
    lista = []
    for n in range(24):
        avg_speed=round(speeds[n]/counts[n],2)
        lista.append(avg_speed)
    return lista


#functions for counting accidents

def accidents_per_day_week(data):
    """cuenta los accidentes de cada día de la semana."""
    counts = []
    for day in range(7):
        counts.append(0)
        for row in data:
            if row[0]==day and row[4]==True:
                counts[day]+=1
    return counts

def accidents_per_hour_day(data):
    """Cuenta los accidentes de cada hora"""
    counts = []
    for hour in range(24):
        counts.append(0)
        for row in data:
            if row[1]==hour and row[4]==True:
                counts[hour]+=1
    return counts

def accidents_analysis(data):
    """regresa las dos listas juntas, primero por día y luego por hora"""
    return [accidents_per_day_week(data),accidents_per_hour_day(data)]

def count_of_crashes_per_column(data, column):
    """Como la de valores de arriba pero solo cuenta las filas que tuvieron accidente."""
    # mismos valores únicos para que el orden sea igual a la otra lista
    values = count_of_values_per_column(data, column)
    unique_values = values[0]
    counts = []
    for n in range(len(unique_values)):
        counts.append(0)
    for row in data:
        # se salta las filas sin accidente
        if row[4]:
            for n in range(len(unique_values)):
                if row[column]==unique_values[n]:
                    counts[n]+=1
    return [unique_values,counts]


#functions for getting rates

def accident_rate_per_column(data, column):
    """accident rate for every value in a column, crashes divided by records"""
    values=count_of_values_per_column(data, column)
    crashes=count_of_crashes_per_column(data, column)
    names=values[0]
    rates=[]
    for n in range(len(names)):
        rate=crashes[1][n]/values[1][n]
        # 3 decimals is enough
        rates.append(round(rate,3))
    return [names,rates]


#functions for graphing

def print_bar_graph(x,y,title="",x_label="",y_label=""):
    """Simple blue bar graph with a title and labels."""
    plt.bar(x, y, color = "blue",align="center")
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.show()

def print_two_bar_graphs(x, y, x2, y2, title="", x_label="", y_label="", title2="", x_label2="", y_label2=""):
    """dos gráficas de barras lado a lado, azul a la izquierda y roja a la derecha"""
    # 1 fila con 2 gráficas
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    ax1.bar(x, y, color="blue", align="center")
    ax1.set_title(title)
    ax1.set_xlabel(x_label)
    ax1.set_ylabel(y_label)
    ax2.bar(x2, y2, color="red", align="center")
    ax2.set_title(title2)
    ax2.set_xlabel(x_label2)
    ax2.set_ylabel(y_label2)
    # para que los títulos y etiquetas no se encimen
    plt.tight_layout()
    plt.show()

def scatterplot(data):
    """Gráfica de dispersión de tráfico contra velocidad, también la guarda como png"""
    traffic=[]
    avg_speed=[]
    for row in data:
        traffic.append(row[2])
        avg_speed.append(row[3])
    # alpha hace los puntos transparentes, así se notan más las partes llenas
    plt.scatter(traffic, avg_speed, alpha=0.4)
    plt.xlabel("Vehicle count")
    plt.ylabel("Average speed (km/h)")
    plt.title("Traffic vs Average speed")
    plt.savefig("scatter_traffic_speed.png")
    plt.show()


#functions for predicting risk

def get_median(values):
    """regresa el valor de en medio de una lista."""
    sorted_vals= sorted(values)
    n = len(sorted_vals)
    mid=n//2
    # si es par hay dos en medio, entonces sacamos su promedio
    if n % 2 == 0:
        return (sorted_vals[mid-1] + sorted_vals[mid]) / 2
    else:
        return sorted_vals[mid]

def calc_risk_stats(data):
    """Saca todo lo que necesita la predicción. la tasa normal de accidentes, las medianas, y cuánto cambia el riesgo según el día, la hora, el clima, el camino, el tráfico y la velocidad"""
    total_accidents=0
    vehicles_list=[]
    speeds_list=[]
    for row in data:
        vehicles_list.append(row[2])
        speeds_list.append(row[3])
        if row[4]==True:
            total_accidents+=1

    # Baseline es la tasa de accidentes de todo el dataset
    baseline = total_accidents / len(data)
    med_vehicles = get_median(vehicles_list)
    med_speed = get_median(speeds_list)

    # un multiplicador arriba de 1 es más accidentes de lo normal, abajo de 1 es menos
    day_mult = {}
    hour_mult = {}
    weather_mult = {}
    road_mult = {}

    day_counts = count_values_per_day(data)
    day_accidents = accidents_per_day_week(data)
    for d in range(7):
        if day_counts[d] > 0:
            day_mult[d] = (day_accidents[d]/day_counts[d]) / baseline
        # si no hay registros se queda neutral
        else:
            day_mult[d] = 1.0

    hour_counts = count_of_values_per_hour(data)
    hour_accidents = accidents_per_hour_day(data)
    for h in range(24):
        if hour_counts[h] > 0:
            hour_mult[h] = (hour_accidents[h]/hour_counts[h]) / baseline
        else:
            hour_mult[h] = 1.0

    # el clima es la columna 5 y el camino la 6, mismos pasos para los dos
    for col, target_dict in [(5, weather_mult), (6, road_mult)]:
        values = count_of_values_per_column(data, col)
        crashes = count_of_crashes_per_column(data, col)
        for n in range(len(values[0])):
            # en minúsculas para que coincida con lo que elige el usuario
            name = values[0][n].strip().lower()
            target_dict[name] = (crashes[1][n]/values[1][n])/baseline

    veh_mult = {"above": 1.0, "below": 1.0}
    spd_mult = {"above": 1.0, "below": 1.0}

    # El tráfico y la velocidad se dividen en dos grupos, arriba y abajo de la mediana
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
    """Junta todos los multiplicadores para una situación y dice si el riesgo es LOW, MEDIUM o HIGH"""
    baseline = stats[0]
    # de qué lado de la mediana estamos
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

    # si falta algo cuenta como 1, así no cambia nada
    d_m = stats[3][day] if day in stats[3] else 1.0
    h_m = stats[4][hour] if hour in stats[4] else 1.0
    w_m = stats[7][w_clean] if w_clean in stats[7] else 1.0
    r_m = stats[8][r_clean] if r_clean in stats[8] else 1.0

    # empieza con la tasa normal y multiplica todo
    score = baseline * d_m * h_m * stats[5][v_key] * stats[6][s_key] * w_m * r_m

    # los límites son 0.8 y 1.5 veces la tasa normal
    if score < baseline * 0.8:
        return "LOW"
    elif score < baseline * 1.5:
        return "MEDIUM"
    else:
        return "HIGH"

def export_predictions_csv(header, data):
    """Hace un csv nuevo con el nivel de riesgo en cada fila, luego imprime las primeras 30."""
    stats = calc_risk_stats(data)
    new_header = header + ["risk_level"]
    new_data=[]

    with open("Dataset_with_predictions.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(new_header)
        for row in data:
            risk = get_risk_level(stats,row[0],row[1],row[2],row[3],row[5],row[6])
            # otra vez 0 y 1 para que se vea como el archivo original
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
    """imprime el menú y regresa la opción que eligió el usuario"""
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
    """Carga los datos una vez y sigue mostrando el menú hasta que el usuario elige 0."""
    almost_dataset=read_dataset()
    header=almost_dataset[0]
    # data es todo menos el header, ya convertido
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
            # menos 1 porque el dataset empieza en 0 para el lunes
            day=ask_int("\nDay of week \n1. Monday \n2. Tuesday \n3. Wednesday \n4. Thursday \n5. Friday \n6. Saturday \n7. Sunday:\n ",1,7)-1
            hour=ask_int("\nHour of day (0-23): ",0,23)
            vehicles=ask_int("\nVehicle count: ",0,100000)
            speed=ask_float("\nAverage speed (km/h): ")
            # Cambia los números del menú por los nombres que usa el dataset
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
