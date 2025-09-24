def kalvin(temp):
    if temp >= 220:
        return 'Без трусів'
    elif 150 <= temp <= 219:
        return 'Труси'
    elif 0 <= temp <= 149:
        return 'Худі'
    elif temp <= -1:
        return 'Пуховик і термотруси'


def celcium(temp):
    if temp >= 15:
        return 'Без трусів'
    elif 5 <= temp <= 14:
        return 'Труси'
    elif -5 <= temp <= 4:
        return 'Худі'
    elif temp <= -6:
        return 'Пуховик і термотруси'


def farengeit(temp):
    if temp >= 55:
        return 'Без трусів'
    elif 35 <= temp <= 54:
        return 'Труси'
    elif 0 <= temp <= 34:
        return 'Худі'
    elif temp <= -1:
        return 'Пуховик і термотруси'


def dress(type_temp_to):
    def my_decorator(func):
        def wrapper(temp, type_temp, speed_wind=0):
            temperature = func(temp, type_temp, speed_wind=0)
            temp = temperature[type_temp_to][type_temp]
            t = {
                'Фаренгейт': farengeit,
                'Кельвін': kalvin,
                'celcium': celcium
            }
            return t[type_temp_to](temp)
        return wrapper
    return my_decorator


@dress('celcium')
def what_to_dress(temp, type_temp, speed_wind=0):
    types_of_temperature_to_celcium = {
        'Фаренгейт': (temp - 32) / 1.8,
        'Кельвін': temp - 273.15,
        'celcium': temp
    }
    types_of_temperature_to_f = {
        'Фаренгейт': temp,
        'Кельвін': (temp - 273.15) * 9 / 5 + 32,
        'celcium': temp * 9 / 5 + 32
    }
    types_of_temperature_to_k = {
        'Кельвін': temp,
        'Фаренгейт': (temp - 32) * 5 / 9 + 273.15,

        'celcium': temp + 273.15
    }
    temperature = {
        'Фаренгейт': types_of_temperature_to_f,
        'Кельвін': types_of_temperature_to_k,
        'celcium': types_of_temperature_to_celcium
    }
    return temperature


print(what_to_dress(10, 'Кельвін'))
