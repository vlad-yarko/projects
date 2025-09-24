def create_to_do_list():
    print("Hello! Here you can write your duties! For escape just input 'stop'")
    list_of_duties = []
    task = input("Enter your task or quit: ")
    while task != "stop":
        list_of_duties.append(task)
        task = input("Enter your task or quit: ")
    print("Good luck")
    print()
    for ind, elem in enumerate(list_of_duties):
        print(f"{ind + 1}: {elem}")
    return list_of_duties


def change_list():
    to_do_list = create_to_do_list()
    print()
    change = input("Do you wanna do some changes in your list? (yes/no): ")
    print()
    if change.lower() == "yes":
        print("Hello! Here you can change something in your list! For quit input stop")
        ind_of_task = input("Enter number of your task: ")
        while ind_of_task.lower() != "stop":
            try:
                if 1 <= int(ind_of_task) <= len(to_do_list) - 1:
                    to_do_list.remove(to_do_list[int(ind_of_task) - 1])
                    print("Great")
                    print()
                    for ind, elem in enumerate(to_do_list):
                        print(f"{ind + 1}: {elem}")
                    print()
                    ind_of_task = input("Enter number of your task: ")
                else:
                    print("Your task is not found")
                    print()
                    ind_of_task = input("Try again: ")
            except ValueError:
                ind_of_task = input("It is not number stupid! ")
        print("Okay. See you soon!")
        print()
        for ind, elem in enumerate(to_do_list):
            print(f"{ind + 1}: {elem}")
    else:
        print("By")
    return to_do_list


change_list()


