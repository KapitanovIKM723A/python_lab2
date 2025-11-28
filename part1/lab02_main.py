import stats_module as sm

def parse_input(input_str):
    """Перетворює введений рядок на список дійсних чисел (з перевіркою)."""
    try:
        return [float(x) for x in input_str.split()]
    except ValueError:
        print("Помилка: введені дані мають містити лише числа, розділені пробілами.")
        return []

def create_data_dict(temp_list, hum_list, pres_list):
    """Формує словник даних з мітками часу."""
    count = min(len(temp_list), len(hum_list), len(pres_list))
    
    labels = [f"T{i+1}" for i in range(count)]
    
    temp_dict = dict(zip(labels, temp_list[:count]))
    hum_dict = dict(zip(labels, hum_list[:count]))
    pres_dict = dict(zip(labels, pres_list[:count]))
    
    return {
        "temperature": temp_dict,
        "humidity": hum_dict,
        "pressure": pres_dict
    }

def process_measurements(title, data_dict, threshold):
    """Виводить таблицю та статистику для заданого виду даних."""
    sm.show_table(data_dict, title)
    
    avg_val = sm.get_average(data_dict)
    min_val = sm.get_min(data_dict)
    max_val = sm.get_max(data_dict)
    med_val = sm.get_median(data_dict)
    
    jumps = sm.find_jumps(data_dict, threshold)
    
    print(f"Середнє значення: {avg_val:.2f}")
    print(f"Мінімум: {min_val}")
    print(f"Максимум: {max_val}")
    print(f"Медіана: {med_val}")
    
    if jumps:
        print(f"Різкі перепади: {', '.join(jumps)}")
    else:
        print("Різких перепадів не виявлено.")
    print("\n")

def main():
    print("=== Обробка показів системи 'Розумний будинок' ===")
    
    t_str = input("Введіть температури (°C): ")
    h_str = input("Введіть вологість (%): ")
    p_str = input("Введіть тиск (Па): ")
    
    temp_list = parse_input(t_str)
    hum_list = parse_input(h_str)
    pres_list = parse_input(p_str)
    
    if not (temp_list and hum_list and pres_list):
        print("Помилка: Некоректні вхідні дані.")
        return

    full_data = create_data_dict(temp_list, hum_list, pres_list)
    
    process_measurements("Temperature", full_data["temperature"], threshold=7)
    process_measurements("Humidity", full_data["humidity"], threshold=20)
    process_measurements("Pressure", full_data["pressure"], threshold=5000)

if __name__ == "__main__":
    main()