# ---------------- Hint ----------------------------------------------------------------
# Как создать класс:  class <имя суперкласса>:
# Когда создают класс, круглые скобки можно не указывать.
# Как создать подкласс:
# Когда создают подкласс, в круглых скобках указывают имя суперкласса. Вот так:

# class <имя подкласса>(<имя суперкласса>):
#     ... # тут будут методы подкласса


# class Bird:                          # 1. Класс (суперкласс)
#     species = 'Птица'                # 2. Атрибут класса

#     def __init__(self, energy):      # 3. Конструктор; energy — параметр
#         self.energy = energy         # 4. Атрибут экземпляра (он же «поле»)

#     def fly(self, distance):         # 5. Метод; distance — параметр
#         self.energy -= distance
#         return self.energy


# eagle = Bird(100)                    # 6. Объект (экземпляр класса); 100 — аргумент
# eagle.fly(20)                        # Вызов метода; 20 — аргумент
# ---------------------------------------------------------------------------------

# ------------ Task_1 -------------------------------------------------------------

# class Organism:
#     def eat(self):
#         print ( 'Я ем...')

#     def sleep(self):
#         print ( 'Я сплю...'

# class Animal(Organism):          # класс Animal — наследник класса Organism
#     def move(self):              # метод move() — уникальный метод подкласса
#         print ( 'Я двигаюсь...' )  # общие методы описывать не пришлось

# animal = Animal()
# print  (animal.eat())
# ---------------------------------------------------------------------------------


# ------------ Task_2 -------------------------------------------------------------
# создай суперкласс ElectronicDevice
# class ElectronicDevice:

#     def power_on(self):
#         print('Устройство включено')

#     def power_off(self):
#         print('Устройство выключено')


# # создай подкласс Television
# class Television(ElectronicDevice):
#     def change_channel(self):
#         print('Канал был изменен')


# # создай подкласс Computer
# class Computer(ElectronicDevice):
#     def open_application(self):
#         print('Приложение было открыто')


# tv = Television()
# pc = Computer()

# tv.change_channel()
# tv.power_off()
# pc.power_on()
# pc.open_application()

# ------------- Task_3 -----------------------------------------

# class Medication:
#     def __init__(self, name, dosage):
#         self.name = name
#         self.dosage = dosage

#     def consume(self):
#         print(f'Принято лекарство - {self.name}. Доза - {self.dosage}')


# class Tablet(Medication):
#     # напиши конструктор, вызови в нём конструктор суперкласса и добавь новый атрибут colour
#     def __init__(self, name, dosage, colour):
#         self.colour = colour
#         Medication.__init__(self, name, dosage)

#     def print_colour(self):
#         print(f'Цвет таблетки - {self.colour}')


# tablet = Tablet('Наследин', '2', 'Белый')
# tablet.consume()       # Принято лекарство - Наследин. Доза - 2
# tablet.print_colour()  # Цвет таблетки - Белый

# ------------- Task_4 -----------------------------------------

# class Tester:
#     def __init__(self, name):
#         self.name = name

#     def test(self):
#         return f'Тестировщик {self.name} проводит тестирование'

# # допиши свой код здесь

# class Autotester(Tester):
#     def __init__(self, name, tool):
#         self.tool = tool
#         super().__init__(name)

#     def test(self):
#         return f'Автотестировщик {self.name} проводит тестирование с помощью {self.tool}'

# tester = Tester('Иван')
# autotester = Autotester('Маша', 'Selenium')

# print(tester.test())
# print(autotester.test())


# # ------------- Task_5 -----------------------------------------
# class Artist:
#     def __init__(self):
#         self.art_creation_time = 5  # часов на одну картину

#     def create_art(self, time):
#         return time // self.art_creation_time


# class Sculptor(Artist):
#     def __init__(self):
#         super().__init__()
#         self.stone_needed = 3  # камня на одну скульптуру

#     # переопредели метод create_art()
#     def create_art(self, stone):
#         return stone // self.stone_needed


# painter = Artist()
# print(painter.create_art(20))  # 4 картины

# sculptor = Sculptor()
# print(sculptor.create_art(8))  # 2 скульптуры

# Условие Задания 5
# Есть суперкласс Artist, который описывает художника.
# У этого класса есть метод create_art(). Он принимает один аргумент — время, которое художник потратит на создание произведения искусства.
# По умолчанию это 5 часов. Метод create_art() возвращает количество произведений искусства, которые художник может создать за указанное время.
# Подкласс Sculptor наследуется от Artist.
# Тебе нужно переопределить в нём метод create_art() так, чтобы он принимал количество камня — stone, а не времени — time.
# Метод create_art() должен возвращать количество скульптур, которые скульптор может создать из заданного количества камня.

# # ------------- Task_6 -----------------------------------------
# class Person:
#     def __init__(self, name):
#         self.name = name

#     def introduce(self):
#         print(f'Привет, меня зовут {self.name}.')


# class SpiderMan(Person):
#     def __init__(self, name):
#         super().__init__(name)

#     def introduce(self, with_identity=False):
#         super().introduce()
#         if with_identity: print(f'Но вы можете знать меня как Человека-паука.')


# peter = SpiderMan('Питер Паркер')
# peter.introduce(with_identity=True)
# # Привет, меня зовут Питер Паркер.
# # Но вы можете знать меня как Человека-паука.
#
# # ------------- Task_7 -----------------------------------------
# class BankAccount:
#     def __init__(self, balance):
#         self.balance = balance

#     def withdraw(self, amount):
#         self.balance -= amount

#         return self.balance


# # наследуй класс от BankAccount и переопредели метод withdraw
# class SavingsAccount(BankAccount):
#     def __init__(self, balance, interest_rate):
#         self.interest_rate = interest_rate  # годовая процентная ставка по счёту
#         super().__init__(balance)

#     def withdraw(self, amount):
#         commission = amount * self.interest_rate
#         return super().withdraw(amount + commission)


# # пример использования
# acc = BankAccount(1000)
# print(acc.withdraw(100))  # вывод: 900

# savings_acc = SavingsAccount(1000, 0.05)
# print(savings_acc.withdraw(100))  # вывод: 895

# Задание 7
# Есть суперкласс BankAccount, который описывает банковский счёт. В классе реализован метод withdraw() — снятие денег со счёта.
# Что нужно сделать:
# 1. Создай подкласс SavingsAccount. В нём нужно вызывать конструктор суперкласса с balance.
# Дополнительно должна быть переменная interest_rate: это годовая процентная ставка по счёту, которая также задаётся в конструкторе.
# 2. В классе SavingsAccount переопредели метод withdraw():
#     - Рассчитывается комиссия commission. Она равна amount, умноженному на процентную ставку.
#     - Комиссия списывается вместе с суммой снятия. Используется метод withdraw() суперкласса.
# ----------------  Task_8 --------------------------------------
# создай классы Animal, Dog и Cat, в каждом из которых будет метод make_sound


# class Animal:
#     def __init__(self, energy):
#         self.energy = energy

#     def make_sound(self):
#         self.energy -= 5
#         return self.energy


# class Dog(Animal):
#     def __init__(self, energy):
#         super().__init__(energy)

#     def make_sound(self):
#         self.energy -=10
#         print (f'Гав')
#         return self.energy


# class Cat(Animal):
#     def __init__(self, energy):
#         super().__init__(energy)

#     def make_sound(self):
#         self.energy -=2
#         print (f'Мяу')
#         return self.energy


# # пример использования
# animal = Animal(100)
# print(animal.make_sound())  # вывод: 95

# dog = Dog(100)
# print(dog.make_sound())  # вывод: 'Гав' 90

# cat = Cat(100)
# print(cat.make_sound())  # вывод: 'Мяу' 98

# Задание 3:
# Создай суперкласс и два подкласса, в которых ты переопределишь метод.
# 1. Создай класс Animal. В нём есть:
#   - Атрибут energy. Он показывает текущую энергию животного.
#   - Метод make_sound(), который снижает энергию животного на 5 единиц при каждом вызове.
#     Не забудь сделать return текущей энергии после снижения.

# 2. Создай класс Dog, который наследуется от Animal.
#    Переопредели метод make_sound() так, чтобы при его вызове печаталось 'Гав' и энергия снижалась на 10 единиц, а не на 5.

# 3. Создай класс Cat, который также наследуется от Animal.
#    Переопредели метод make_sound() так, чтобы при его вызове печаталось 'Мяу' и энергия снижалась только на 2 единицы.

# -------------------- Task_9 ------------------------------------------------


# class Car:
#     def calculate_travel_time(self, distance):
#         return distance / 60


# class Bicycle:
#     def calculate_travel_time(self, distance):

#         return distance / 15


# car = Car()
# bicycle = Bicycle()

# print(car.calculate_travel_time(120))
# print(bicycle.calculate_travel_time(45))


# вызови метод calculate_travel_time() для каждого экземпляра,
# передав в качестве параметра расстояние
# ------------------------------------------------------------------------------
# Задание. Потренируйся с переопределением напоследок.
# Созданы два класса, Car и Bicycle, каждый из которых имеет метод calculate_travel_time().
# Метод должен:
#   - Принимать расстояние distance в километрах.
#   - Вычислять время в пути в часах, основываясь на средней скорости для каждого типа транспортного средства (время = расстояние / скорость):
#       - для автомобиля средняя скорость — 60 км/ч;
#       - для велосипеда средняя скорость — 15 км/ч.

# Задача — реализовать методы calculate_travel_time() для каждого класса.
# Вызвать метод calculate_travel_time() для каждого экземпляра, передав в качестве параметра расстояние: 120 для car и 45 для bicycle.


# ------------------------------- Task_10 --------------------------------------------

# class Animal:
#     distance_travelled = 0
#     calories_consumed = 0

#     def move(self):
#         self.distance_travelled += 5
#         return self.distance_travelled

#     def eat(self):
#         self.calories_consumed += 10
#         return self.calories_consumed


# class Plant:
#     height = 0
#     energy_stored = 0

#     def grow(self):
#         self.height += 1
#         return self.height

#     def photosynthesize(self):
#         self.energy_stored += 10
#         return self.energy_stored


# # добавь класс ZombieHerbivore, который наследуется от Animal и Plant

# ----------------------- Task_11 --------------------------------------------
# '''
# Задание
# Ты разрабатываешь компьютерную игру. В ней есть два типа персонажей:
# Воин обладает большой силой и здоровьем
# Маг — магическими способностями и интеллектом.
# Задача — создать класс BattleMage, который будет сочетать в себе свойства и способности обоих классов.
# Используй множественное наследование: не забудь создать конструктор класса и добавить в него инициализацию классов родителей.
# '''


# class Warrior:
#     def __init__(self):
#         self.strength = 10
#         self.health = 100

#     def attack(self):
#         attack_power = self.strength * 5
#         print(f'Атакуем с силой {attack_power}!')


# class Mage:
#     def __init__(self):
#         self.magic = 10
#         self.intelligence = 10

#     def cast_spell(self):
#         spell_power = self.magic * self.intelligence
#         print(f'Применяем заклинание силой {spell_power}!')


# # реализуй класс BattleMage с множественным наследованием
# class BattleMage(Warrior, Mage):
#     def __init__(self):
#         Warrior.__init__(self)
#         Mage.__init__(self)


# battleMage = BattleMage()
# battleMage.attack()
# battleMage.cast_spell()

# -------------------- Task_12 -----------------------------------------
# '''
# Задание
# Есть класс Animal и два его подкласса: Dog и Cat.
# Класс CatDog пытается наследоваться от Animal, Dog и Cat. Хочется, чтобы CatDog мог использовать уникальные методы обоих классов.
# Но из-за текущего порядка наследования это невозможно.

# Исправь и доработай код:

#  - В классе CatDog убери наследование от класса Animal. Это лишнее, потому что классы Dog и Cat уже наследуются от него.
#  - Добавь в класс CatDog свой метод sound(), который выводит Мяу! Гав!.
#    Для этого:
#     - Вызови метод sound() из класса Cat. Помни, что в множественном наследовании не нужно использовать super(): обращайся через имя суперкласса.
#     - Добавь к результату пробел: ' '.
#     - Добавь к результату вызов метода sound() из класса Dog.
# '''


# class Animal:
#     def sound(self):
#         return 'тихое молчание'


# class Dog(Animal):
#     def sound(self):
#         return 'Гав!'


# class Cat(Animal):
#     def sound(self):
#         return 'Мяу!'


# class CatDog( Dog, Cat):
#     def sound(self):
#         return Cat.sound(self) + ' ' + Dog.sound(self)


# my_pet = CatDog()
# print(my_pet.sound())
# # TypeError: Cannot create a consistent method resolution
# # order (MRO) for bases Animal, Dog, Cat

# ----------------------------- Task_13 ----------------------------------------
# class SleepMixin:

#     def start_sleeping(self):
#         print('Засыпаю...')

#     def stop_sleeping(self):
#         print('Просыпаюсь!')

# class EatMixin:
#     def __init__(self):
#         self.is_eating = False
#         self.food = None

#     def start_eating(self, food):
#         self.is_eating = True
#         self.food = food
#         print(f'Начинаю есть {food}...')

#     def stop_eating(self):
#         self.is_eating = False
#         print(f'Закончил есть {self.food}!')
#         self.food = None

# class Human(SleepMixin, EatMixin):
#     def __init__(self):
#         SleepMixin.__init__(self)
#         EatMixin.__init__(self)

#     def go_to_work(self):
#         print('Иду на работу!')

# bob = Human()
# bob.start_sleeping()  # Засыпаю...
# bob.stop_sleeping()   # Просыпаюсь!
# print(bob.is_eating, bob.food) # False, None
# bob.start_eating('яблоко')  # Начинаю есть яблоко...
# print(bob.is_eating, bob.food)  # True, 'яблоко'
# bob.stop_eating()     # Закончил есть!
# print(bob.is_eating, bob.food)  # False, 'яблоко'
# bob.go_to_work()      # Иду на работу!  

# ----------- Task_14 -------------------------------------------

# Задание 2
# Представь, что разрабатываешь игру, в которой есть разные типы существ: люди, вампиры, оборотни. 
# Вампиры умеют превращаться в летучих мышей
# Оборотни — в волков.
# Люди, не обладая подобными способностями, тем не менее могут бежать. 

# Задача — создать миксины, которые будут обеспечивать эти функции.

# 1. Создай миксин BatTransformableMixin.
#   - Он должен содержать метод transform_into_bat(), который будет возвращать строку 'Превращение в летучую мышь'.

# 2. Создай миксин WolfTransformableMixin.
#   -  Этот миксин должен содержать метод transform_into_wolf(), который будет возвращать строку 'Превращение в волка'.

# 3. Создай миксин RunnableMixin.
#   - Этот миксин должен содержать метод run(), который будет возвращать строку 'Беги, Форрест, беги!'.

# 4. Создай классы Human, Vampire и Werewolf.
#   - Класс Human должен использовать миксин RunnableMixin.
#   - Класс Vampire должен использовать миксины BatTransformableMixin и RunnableMixin.
#   - Класс Werewolf должен использовать миксин WolfTransformableMixin.

# Посмотри, что напечатают методы, вызванные для объектов human, vampire и werewolf.



# место для миксинов
# class BatTransformableMixin:
#     def transform_into_bat(self):
#         return 'Превращение в летучую мышь'

# class WolfTransformableMixin:
#     def transform_into_wolf(self):
#         return 'Превращение в волка'

# class RunnableMixin:
#     def run(self):
#         return 'Беги, Форрест, беги!'




# # наследуется от RunnableMixin
# class Human(RunnableMixin):
#     pass


# # наследуется от BatTransformableMixin и RunnableMixin
# class Vampire(BatTransformableMixin, RunnableMixin):
#     pass


# # наследуется от WolfTransformableMixin
# class Werewolf(WolfTransformableMixin):
#     pass


# human = Human()
# vampire = Vampire()
# werewolf = Werewolf()

# print(human.run())                      
# print(vampire.run())                    
# print(vampire.transform_into_bat())     
# print(werewolf.transform_into_wolf())

# -------- Task_15 --------------------------------------

# Задание 2
# Есть класс «Куб», который принимает на вход длину и площадь одной стороны. Общая площадь куба — атрибут, который нужно рассчитать. 
# Допиши статический метод get_cube_area, который рассчитывает площадь. Формула для расчёта площади куба: area = s х 6, где s — площадь одной стороны.

# class Cube:

#     # напиши метод тут
#     @staticmethod
#     def get_cube_area(one_side_area):
#         return one_side_area * 6 

#     def __init__(self, side_length, one_side_area):
#         self.side_length = side_length
#         self.area = self.get_cube_area(one_side_area)

# print(Cube.get_cube_area(3))

# ------------- Task_16 ---------------------------------------

# # так работать не будет: нужно обратиться к объекту или классу
# cat_character = get_cat_character('Misa', 'Ragdoll')
# print(сat_character)

# # так нормально: обратились к классу
# cat_character = Cat.get_cat_character('Misa', 'Ragdoll')
# print(cat_character) 

# ---------------- Task_17 ---------------------------------------
# Задание 1
# Есть класс «Кот». Чтобы создать его экземпляр, нужно передать имя кота. Но так получилось, что имени ещё нет: его только предстоит придумать. 
# Напиши метод класса так, чтобы объект можно было создать без имени. Пусть он выбирает рандомное временное имя из заготовленного списка sample_names.
# Используй метод choice() из библиотеки random.
# Создай кота и выведи на экран его имя.

# import random


# class Cat:

#     def __init__(self, name):
#         self.name = name
#         self.head = 1
#         self.tail = 1
#         self.paws = 4

#     @classmethod
#     def without_name(cls):
#         sample_names = ['Барсик', 'Снежинка', 'Миса', 'Феликс']
#         return cls(random.choice(sample_names))

# cat = Cat.without_name()
# print(cat.name)

# ---------------------- Task_18 ---------------------------------------
# Задание 2
# Есть много вариантов пиццы: маргарита, гавайская и так далее. Каждому названию соответствует свой набор ингредиентов.
# Можно каждый раз для создания объекта передавать список ингредиентов. 
# Условно, если тебе нужно пять объектов, понадобится пять раз передать один и тот же список. Но зачем, если можно написать метод класса? 
# Он будет создавать объект с установленным набором данных. На вход такого метода ничего передавать не придётся.

# Напиши два метода класса, которые создают объекты с определёнными ингредиентами:
#   margherita — mozzarella, tomatoes;
#   hawaiian — mozzarella, tomatoes, ananas, ham.

# class Pizza:
#     def __init__(self, ingredients):
#         self.ingredients = ingredients

#     @classmethod
#     def create_margherita(cls):
#         ingredients = ['mozzarella', 'tomatoes']
#         return cls(ingredients)

#     @classmethod
#     def create_hawaiian(cls):
#         ingredients = ['mozzarella', 'tomatoes', 'ananas', 'ham']
#         return cls(ingredients)

# print(Pizza.create_margherita().ingredients) # ['mozzarella', 'tomatoes']
# print(Pizza.create_hawaiian().ingredients) # ['mozzarella', 'tomatoes', 'ananas', 'ham']

# ---------------------- Task_18_1 ---------------------------------------

# Отлично, давай закрепим @classmethod, атрибуты класса и return cls(...) на похожем по духу, но чуть более практичном задании.

# Задание: Счётчик и фабрики для Book

# Сделай класс Book, который описывает книгу:
#   название (title: строка);
#   количество страниц (pages: целое число).
#   У класса должен быть атрибут total_books = 0 — сколько всего книг создано.

# Что нужно сделать:
#   В __init__(self, title, pages) сохрани title и pages, и увеличь счётчик созданных книг на 1.
#   Напиши метод класса (@classmethod) get_book_info(cls, title, pages) — пусть он создаёт и возвращает новый объект книги через cls(title, pages).
#   Напиши ещё один метод класса (@classmethod) short_story(cls, title) — пусть создаёт книгу с переданным названием и фиксированным количеством страниц 50 
#   (через cls(title, 50)).
#   Напиши третий метод класса (@classmethod) books_count(cls) — пусть возвращает строку вида f'Создано книг: {cls.total_books}'.

# Проверка
# Создай пару книг напрямую Book('1984', 328) и через методы класса Book.get_book_info(...), Book.short_story(...).
# Вызови Book.books_count() и проверь атрибуты созданных объектов (например, через vars() или обращение к .title и .pages).
# Набросай свой вариант — посмотрим, как ты напишешь сами методы класса и как будешь их вызывать!

class Book:

    total_books = 0

    def __init__(self, title:str, pages:int):
        self.title = title
        self.pages = pages
        Book.total_books += 1

    @classmethod
    def get_book_info(cls, title, pages):
        return cls(title, pages)

    @classmethod
    def short_story(cls, title):
        return cls(title, 50)
    
    @classmethod
    def books_count(cls):
        return f'Создано книг {cls.total_books}'

book1 = Book('1984', 328)
book2 = Book('1408', 74)

book3 = Book.get_book_info('книга 3', 123)
book4 = Book.short_story('рассказы')

print(Book.books_count())
print(vars(book1))
print(vars(book2))
print(vars(book3))
print(vars(book4))




