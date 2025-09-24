def update_lights(current):
    if current == "green":
        return "yellow"
    elif current == "yellow":
        return "red"
    elif current == "red":
        return "green"

current_state = input("Enter a collor bro (green, yellow or red): ")

next_state = update_lights(current_state)

print(next_state)