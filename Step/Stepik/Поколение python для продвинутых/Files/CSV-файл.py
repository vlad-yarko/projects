def read_csv():
    with open('data.csv', 'r', encoding='utf-8') as file:
        columns = file.readline().rstrip().split(',')
        all_info = []
        for line in file:
            line = line.rstrip().split(',')
            info = dict(zip(columns, line))
            all_info.append(info)
        print(all_info)


read_csv()