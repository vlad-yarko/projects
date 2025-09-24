n = int(input())

def hours(minutes):
    hour = 60
    return f"{minutes} мин - это {minutes // hour} час {minutes % hour} минут."

print(hours(n))