from datetime import date

class Worker:
    pay_rise = 1.15
    quantity_of_workers = 0

    def __init__(self, name, last_name):
        self.name = name
        self.last_name = last_name

        Worker.quantity_of_workers += 1

    @staticmethod
    def is_working_day(date):
        if date.weekday() in (6, 7):
            return False
        return True


worker1 = Worker('bob', 'coco')

print(worker1.is_working_day(date(2024, 11, 30)))

print(Worker.is_working_day(date(2024, 11, 30)))