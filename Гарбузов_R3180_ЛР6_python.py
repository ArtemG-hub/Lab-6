class Employee:
    def __init__(self, hours, rate, bonus):
        self.hours = hours
        self.rate = rate
        self.bonus = bonus
    def calc_bonus(self):
        bonus_all = self.hours * self.rate * self.bonus
        return bonus_all
    def __add__(self, other):
        if type(self) != type(other):
            return "Ошибка: разные классы"
        return self.calc_bonus() + other.calc_bonus()

class SeniorEmployee(Employee):
    def __init__(self, hours, rate, bonus, overtime ):
        super().__init__(hours, rate, bonus)
        self.overtime = overtime
    def salary_ratio(self):
        salary = self.hours * self.rate + self.calc_bonus() + self.overtime * 500
        return salary / (self.hours + self.overtime)

class Director(Employee):
    def __init__(self, hours, rate, bonus, extra_pay):
        super().__init__(hours, rate, bonus)
        self.extra_pay = extra_pay
    def salary_ratio(self):
        salary_director = self.hours * self.rate + self.calc_bonus()+ (self.extra_pay)
        return salary_director / self.hours

s1 = SeniorEmployee(160, 500, 0.2, 10)
s2 = SeniorEmployee(160, 600, 0.3, 5)
d1 = Director(160, 1000, 0.5, 20000)

print("Премия старшего сотрудника:", s1.calc_bonus())
print("Соотношение ЗП к часам (старший):", s1.salary_ratio())
print("Соотношение ЗП к часам (директор):", d1.salary_ratio())
print("Сложение одного класса (s1 + s2):", s1 + s2)
print("Сложение разных классов (s1 + d1):", s1 + d1)