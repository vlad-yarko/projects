class Car:
    """Коментарів не буде ибо нефиг"""

    def __init__(self, mark, model, issue_year, color):
        self.mark = mark
        self.model = model
        self.issue_year = issue_year
        self.color = color

    @staticmethod
    def start_engine():
        return 'Engine started'


car1 = Car('Toyota', 'Supra', '2024', 'orange')
car2 = Car('Honda', 'HZ', '1997', 'gray')

