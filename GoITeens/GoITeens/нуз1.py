path_length = int(input('path length> '))
amount_of_passengers = int(input('How many passengers> '))
amount_of_fuel = int(input('How many galon> '))
galon_price = int(input('price of one galon> '))
ticket_price = int(input('Price of one ticket> '))
amount_of_tickets = int(input('How many tickets> '))

time_of_flight = path_length / 500
tickets_price = ticket_price * amount_of_tickets
fuel_price = amount_of_fuel * galon_price
income = tickets_price - fuel_price

print(f'time: {time_of_flight} hours', f'income: {income}', sep='\n')
