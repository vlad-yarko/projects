with open('logfile.txt', 'r', encoding='utf-8') as log, open('output.txt', 'w', encoding='utf-8') as main_file:
    for person in log:
        name, enter, out = person.split(', ')
        enter, out = enter.split(':'), out.split(':')
        en_minutes, out_minutes = int(enter[0]) * 60 + int(enter[1]), int(out[0]) * 60 + int(out[1])
        if out_minutes - en_minutes >= 60:
            print(name, file=main_file)

