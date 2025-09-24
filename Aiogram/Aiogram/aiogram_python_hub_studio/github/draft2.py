def error():
    raise ValueError("Неправильний тип температури")


def dress(func):
    def wrapper(temp, type_temp='celcium', speed_wind=0):
        temp = func(temp, type_temp=type_temp, speed_wind=speed_wind)
        if temp >= 15:
            return 'Без трусів'
        elif 5 <= temp <= 14:
            return 'Труси'
        elif -5 <= temp <= 4:
            return 'Худі'
        elif temp <= -6:
            return 'Пуховик і термотруси'
    return wrapper


@dress
def what_to_dress(temp, type_temp='celcium', speed_wind=0):
    types_of_temperature = {
        'Fahrenheit': (temp - 32) / 1.8,
        'Kelvin': temp - 273.15,
        'celcium': temp
    }
    temp = types_of_temperature.get(type_temp, error())
    return temp


print(what_to_dress(10))
