# Определение Индекса Массы Тела (ИМТ)

"""
    Docstring for body_mass_index
Программа запрашивает рост и вес человека. Затем подсчитывает индекс массы тела (ИМТ) по формуле.
И возвращает пользователю значение ИМТ - вместе с интерпретацией вычисленного значения согласно рекомендациям ВОЗ.
Программа также ведет журнал с записью даты и времени расчета ИМТ для каждого пользователя. 
Данные сохраняются во внешний файл. Есть возможность сортировать данные статистики по величине ИМТ. А также удалять записи
по имени пользователя.          
"""

from datetime import datetime

# Загрузка данных из файла статистики
def load_data():
    try:
        all_statistic = []
        with open('body_mass_index.txt', 'r', encoding='utf-8') as file:
            current_entry = {}
            for line in file:
                line = line.strip()
                if not line:
                    if current_entry:
                        all_statistic.append(current_entry)
                        current_entry = {}
                    continue
                key, value = line.split(':', 1)
                current_entry[key.strip()] = value.strip()
            if current_entry:  # Добавляем последний элемент, если файл не заканчивается пустой строкой
                all_statistic.append(current_entry)
        print('Данные успешно загружены из файла "body_mass_index.txt"')
        return all_statistic
    except FileNotFoundError:
        print('Файл "body_mass_index.txt" не найден. Будет создан при сохранении.')
        return []
    except Exception as e:
        print(f'Произошла ошибка при загрузке файла: {e}')
        return []

# Сохранение данных в файл
def save_data(data):
    try:
        with open('body_mass_index.txt', 'w', encoding='utf-8') as file:  # 'w' — перезапись, чтобы избежать дубликатов
            for item in data:
                for key, value in item.items():
                    file.write(f"{key}: {value}\n")
                file.write("\n")  # Пустая строка между записями
        print('Данные успешно сохранены в файл "body_mass_index.txt"')
    except Exception as e:
        print(f'Произошла ошибка при сохранении файла: {e}')

# Запрос данных у пользователя
def data_user():
    while True: # Блок защиты от ввода нулевых, отрицательных и текстовых данных
        try:
            m = float(input('Введите массу тела в кг: '))
            h = float(input('Введите свой рост в см: '))
            if m > 0 and h > 0:
                break
            else:
                print('\nОшибка: вводимые значения должны быть положительными!\n')
        except ZeroDivisionError:
            print('\nОшибка: вводимые значения должны быть положительными!\n')
        except ValueError:
            print("\nОшибка: нужно ввести число!\n")        
    return m, h

# Расчет ИМТ по формуле
def imt_count():
    m, h = data_user()
    imt = m / ((h/100)**2)
    return m, h, imt

# Таблица значений для интерпретации вычисленного ИМТ
def comment_result():
    table_imt = {
        1: 'Выраженный дефицит массы тела',
        2: 'Недостаточная масса тела (дефицит массы)',
        3: 'Норма',
        4: 'Избыточная масса тела (предожирение)',
        5: 'Ожирение 1 степени',
        6: 'Ожирение 2 степени',
        7: 'Ожирение 3 степени'
            }
    
    user_name = input('Введите имя пользователя для сохранения результатов: ') 
    m, h, imt = imt_count() # Вызов функции расчета ИМТ - вместе со значениями массы и роста

    # Блок интерпретации ИМТ - в соотвествии с таблицей ВОЗ
    if 0 < imt < 16: 
        print(f'\nВычисленное значение ИМТ {imt:.2f}, кг/м2 - это "{table_imt[1]}"')
    elif 16 <= imt < 18.5:
        print(f'\nВычисленное значение ИМТ {imt:.2f}, кг/м2 - это "{table_imt[2]}"')
    elif 18.5 <= imt < 25:
        print(f'\nВычисленное значение ИМТ {imt:.2f}, кг/м2 - это "{table_imt[3]}"')
    elif 25 <= imt < 30:
        print(f'\nВычисленное значение ИМТ {imt:.2f}, кг/м2 - это "{table_imt[4]}"')
    elif 30 <= imt < 35:
        print(f'\nВычисленное значение ИМТ {imt:.2f}, кг/м2 - это "{table_imt[5]}"')
    elif 35 <= imt < 40:
        print(f'\nВычисленное значение ИМТ {imt:.2f}, кг/м2 - это "{table_imt[6]}"')
    elif 40 <= imt:
        print(f'\nВычисленное значение ИМТ {imt:.2f}, кг/м2 - это "{table_imt[7]}"')
    else:
        print(f'Ошибка вычислений!')                
    print ('\nПРИМЕЧАНИЕ: ИМТ следует применять с осторожностью, лишь для ориентировочной оценки. \nНапример, попытка оценить с его помощью телосложение профессиональных спортсменов может дать неверный результат \n(высокое значение индекса в этом случае объясняется развитой мускулатурой).\nДанные приведены в соответствии с рекомендациями ВОЗ.\n'    )
    
    # формирование списка статистики
    date_time = datetime.now() # добавляем текущую дату  
    formatted_date_time = date_time.strftime("%d.%m.%Y %H:%M") # форматируем дату в виде ДД.ММ.ГГГГ ЧЧ:ММ
    user_statistic = {
                'Имя': user_name,
                'Масса тела': m,
                'Рост': h,
                'ИМТ': f'{imt:.2f}',
                'Дата': formatted_date_time
            }
    all_statistic.append(user_statistic) # добавляем словарь текущей статистики в общий список пользователей    
    save_data(all_statistic) # сохраняем данные в файл
    return all_statistic

# Просмотр журнала статистики
def view_result(data):
    if not data:
        print("Нет данных для отображения.")
        return
    for i, entry in enumerate(data, 1):
        print(f"Запись {i}:")
        for key, value in entry.items():
            print(f"  {key}: {value}")
        print()  # Пустая строка между записями

# Удаление записей из журнала статистики
def delete_result():
    name = input("Введите имя пользователя для удаления записи: ")
    global all_statistic
    initial_count = len(all_statistic)
    # Фильтруем записи, проверяя наличие ключа и его значение
    all_statistic = [item for item in all_statistic if item.get('Имя', '') != name]
    if len(all_statistic) < initial_count:
        save_data(all_statistic)
        print(f"Записи пользователя {name} удалены.")
    else:
        print(f"Записей пользователя {name} не найдено.")

# Сортировка данных статистики по ИМТ
def sort_by_bmi(data):
    sorted_data = sorted(data, key=lambda x: float(x['ИМТ']))
    view_result(sorted_data)
    return sorted_data

# Главное меню программы
def main_menu():
    print('\n===== Программа вычисления Индекса Массы Тела (ИМТ) =====')
    print('1 - Рассчитать ИМТ')
    print('2 - Показать статистику')
    print('3 - Сортировка данных по ИМТ')
    print('4 - Удалить запись в журнале')
    print('5 - Выход\n')

# Навигация и выбор пунктов меню
def choise_menu():
    while True:
        main_menu()
        choice = input('>>> ')
        if choice == '1':
            comment_result()
        elif choice == '2':
            view_result(all_statistic)
        elif choice == '3':
            all_statistic[:] = sort_by_bmi(all_statistic)  # Обновляем список и выводим
        elif choice == '4':
            delete_result()            
        elif choice == '5':
            print('До встречи в программе!\n')
            break
        else:
            print('Ошибка! Повторите команду меню (1-5)')

# Запуск программы
if __name__ == "__main__":
    all_statistic = load_data()
    choise_menu()   
  