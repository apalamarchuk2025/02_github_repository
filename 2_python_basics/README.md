# Основи програмування на Python

## Тема

Базові конструкції та вбудовані можливості мови Python.

## Мета

Ознайомитися з основними типами даних, константами, ключовими словами, вбудованими функціями, циклами, розгалуженнями, обробкою винятків, контекстними менеджерами та лямбда-функціями; закріпити матеріал виконанням прикладів у Jupyter Notebook.

## Середовище та файли

- Python 3.15.2 з uv; для ноутбука вибрано ядро з uv-середовища.
- Jupyter Notebook у Visual Studio Code.
- [my_python_basics.ipynb](./my_python_basics.ipynb) містить 8 пар комірок: пояснення Markdown і виконуваний приклад Python для кожного пункту.
- Усі 8 кодових комірок запущено через **Run All**. Виводи збережені в ноутбуці; у поточному файлі лічильники виконання — від 9 до 16.

## Виконані кроки, приклади та результати

### Скріншоти виконання

Знімки послідовно показують комірки ноутбука для пунктів 1–8. На знімку пункту 6 видно код, а фактичний результат виконання наведено нижче та збережено в ноутбуці.

![Пункти 1–2: типи даних і початок прикладу з константами](./pictures/python_basics_1.png)

![Пункти 2–4: ключові слова, вбудовані функції та цикли](./pictures/python_basics_2.png)

![Пункти 5–6: розгалуження та комірка try/except/finally](./pictures/python_basics_3.png)

![Пункти 7–8: контекстний менеджер і lambda-функції з результатами](./pictures/python_basics_4.png)

### 1. Типи даних

Створено значення типів `str`, `int`, `float`, `list`, `dict`, `tuple` і `set`. Для кожного надруковано значення й тип. Множину відсортовано перед виведенням, щоб результат був стабільним.

```python
text_value = "Python"
integer_value = 42
float_value = 3.14
list_value = [1, 2, 3]
dict_value = {"language": "Python", "level": "beginner"}
tuple_value = ("Lviv", "Ukraine")
set_value = {"Python", "Jupyter", "Python"}
print("str:", text_value, "| тип:", type(text_value).__name__)
print("set:", sorted(set_value), "| тип:", type(set_value).__name__)
```

Фактичний результат:

```text
str: Python | тип: str
int: 42 | тип: int
float: 3.14 | тип: float
list: [1, 2, 3] | тип: list
dict: {'language': 'Python', 'level': 'beginner'} | тип: dict
tuple: ('Lviv', 'Ukraine') | тип: tuple
set: ['Jupyter', 'Python'] | тип: set
```

### 2. Вбудовані константи та ключові слова

Надруковано значення `True`, `False`, `None`. Модуль `keyword` показав ключові слова й дозволив порахувати їх для активної версії Python.

```python
import keyword

print("True:", True)
print("False:", False)
print("None:", None)
print("Ключові слова Python:", ", ".join(keyword.kwlist))
print("Кількість ключових слів:", len(keyword.kwlist))
```

Фактичний результат:

```text
True: True
False: False
None: None
Ключові слова Python: False, None, True, and, as, assert, async, await, break, class, continue, def, del, elif, else, except, finally, for, from, global, if, import, in, is, lambda, nonlocal, not, or, pass, raise, return, try, while, with, yield
Кількість ключових слів: 35
```

### 3. Вбудовані функції

Перевірено `abs()` для модуля числа, `len()` для довжини рядка та `sum()` для суми елементів списку.

```python
print("abs(-8):", abs(-8))
print("len('Python'):", len("Python"))
print("sum([1, 2, 3, 4]):", sum([1, 2, 3, 4]))
```

Фактичний результат:

```text
abs(-8): 8
len('Python'): 6
sum([1, 2, 3, 4]): 10
```

### 4. Цикли

Використано `for` з `range()`, `for` з `enumerate()` та `while` зі змінним лічильником.

```python
for number in range(1, 4):
    print("range:", number)

for index, fruit in enumerate(["яблуко", "груша"], start=1):
    print("enumerate:", index, fruit)

counter = 1
while counter <= 3:
    print("while:", counter)
    counter += 1
```

Фактичний результат:

```text
range: 1
range: 2
range: 3
enumerate: 1 яблуко
enumerate: 2 груша
while: 1
while: 2
while: 3
```

### 5. Розгалуження

Приклад `if/elif/else` визначив опис температури, а тернарний вираз — результат за балами.

```python
temperature = 18
if temperature >= 25:
    weather = "тепло"
elif temperature >= 15:
    weather = "помірно"
else:
    weather = "прохолодно"
print("if/elif/else:", weather)

score = 82
result = "зараховано" if score >= 60 else "потрібно повторити"
print("Тернарний вираз:", result)
```

Фактичний результат:

```text
if/elif/else: помірно
Тернарний вираз: зараховано
```

### 6. Обробка помилок

Ділення на нуль спричинило `ZeroDivisionError`; виняток оброблено в `except`, а блок `finally` виконався після цього.

```python
try:
    answer = 10 / 0
    print("Результат:", answer)
except ZeroDivisionError as error:
    print("Перехоплено помилку:", type(error).__name__)
finally:
    print("Блок finally виконався")
```

Фактичний результат:

```text
Перехоплено помилку: ZeroDivisionError
Блок finally виконався
```

### 7. Контекстний менеджер `with`

У тимчасовому каталозі файл записано й прочитано через `with open` (метод `Path.open`). Після виходу з кожного блоку файл автоматично закрито; тимчасовий каталог видаляється.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as temp_dir:
    file_path = Path(temp_dir) / "message.txt"
    with file_path.open("w", encoding="utf-8") as file:
        file.write("Приклад роботи з with")
    print("Файл закрито після запису:", file.closed)

    with file_path.open("r", encoding="utf-8") as file:
        message = file.read()
    print("Прочитаний текст:", message)
    print("Файл закрито після читання:", file.closed)
```

Фактичний результат:

```text
Файл закрито після запису: True
Прочитаний текст: Приклад роботи з with
Файл закрито після читання: True
```

### 8. Лямбда-функції

Одна й та сама операція множення реалізована через `def` і `lambda`. Кортеж аргументів передано з розпакуванням `*arguments`.

```python
def multiply(a, b):
    return a * b

multiply_lambda = lambda a, b: a * b
arguments = (6, 7)
print("Звичайна функція def:", multiply(*arguments))
print("Лямбда-функція:", multiply_lambda(*arguments))
```

Фактичний результат:

```text
Звичайна функція def: 42
Лямбда-функція: 42
```

## Приклади та пояснення від ШІ

- `type(value).__name__` допомагає побачити тип конкретного значення; `set` зберігає лише унікальні елементи.
- `enumerate(sequence, start=1)` зручно повертає номер і значення елемента разом.
- Виняток у `except` не зупинив приклад, а `finally` виконався в будь-якому разі.
- `with` автоматично закриває файловий ресурс. `lambda` підходить для короткого виразу, а `def` — для іменованої функції зі складнішою логікою.
- Приклади були виконані в ноутбуці; наведені вище результати взято зі збережених виводів комірок.

## Висновок: відповіді на 8 запитань

1. **Що зроблено?** Створено ноутбук із поясненнями й прикладами для всіх восьми тем, виконано код і збережено цей звіт.
2. **Чи досягнуто мети?** Так. Основні конструкції Python продемонстровано на коротких практичних прикладах.
3. **Які нові знання здобуто?** Розглянуто типи та колекції, ключові слова, вбудовані функції, цикли, умови, винятки, `with`, `lambda` і розпакування аргументів.
4. **Чи вдалося відповісти на запитання з теми?** Так. У ноутбуці є приклад і пояснення до кожного з восьми пунктів.
5. **Чи виконано завдання?** Так. Усі вісім кодових комірок успішно виконано ядром Python 3.15.2 з uv; виводи збережені.
6. **Які складнощі виникли?** Потрібно було перевірити й явно вибрати uv-ядро, оскільки в інтерфейсі VS Code воно спочатку відображалося короткою назвою `Python`.
7. **Який відгук про роботу?** Приклади короткі, їхній вивід можна одразу порівняти з очікуваним. Це чернетка відгуку, яку можна змінити відповідно до особистих вражень.
8. **Які побажання на майбутнє?** Продовжити навчання на практичних завданнях із функціями, колекціями, файлами та обробкою помилок.
