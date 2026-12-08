# --------------------- Задание 4 --------------------------------------------------------------------------------
# 📎 Напиши класс EmployeeSalary. Он рассчитывает почасовую заработную плату сотрудников за неделю.
# -----------------------------------------------------------------------------------------------------------------
#   1. С помощью переменной hourly_payment установи почасовой уровень оплаты, равный 400.
#   2. Проинициализируй атрибуты name, hours, rest_days, email через конструктор.
#   3. Добавь метод класса get_hours(). Если значение hours неизвестно, метод рассчитывает часы, исходя из количества выходных — rest_days.
#      Формула для этого случая такая: (7 - rest_days) * 8.
#   4. Добавь метод класса get_email(). Если значение email неизвестно, метод генерирует его так: f"{name}@email.com".
#   5. Добавь метод класса set_hourly_payment(). Он меняет значение переменной hourly_payment.
#   6. Добавь метод расчёта заработной платы salary(). Формула расчёта такая: hours * hourly_payment. 

class EmployeeSalary:

    hourly_payment = 400

    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    def get_hours(self):
        if self.hours is None:
            return (7 - self.rest_days) * 8
        else:
            return self.hours

    def get_email(self):
        if self.email is None:
            return f"{self.name}@email.com"
        else:
            return self.email

    @classmethod
    def set_hourly_payment(cls, hourly_payment):
        cls.hourly_payment = hourly_payment

    def salary(self):
        return self.get_hours() * self.hourly_payment

denis = EmployeeSalary('Денис', None, 2, None)
roman = EmployeeSalary('Роман', None, 0, 'roma123@email.com')

print(vars(denis))
print(vars(roman))

print(denis.salary())
print(roman.salary())
print(denis.hourly_payment)
print(roman.hourly_payment)

denis.set_hourly_payment(1000)
print(denis.hourly_payment)
print(roman.hourly_payment)

print(roman.get_email())
print(denis.get_email())
        
    
     


