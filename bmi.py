import sys


def calc_bmi(weight, height):
    h = height / 100
    bmi = weight / (h * h)
    return round(bmi, 1)


CATEGORIES = [
    (16, "виражений дефіцит маси"),
    (18.5, "недостатня маса"),
    (25, "норма"),
    (30, "надлишкова маса"),
    (35, "ожиріння 1 ступеня"),
    (40, "ожиріння 2 ступеня"),
]
SENIOR_AGE = 65
ADULT_AGE = 18


def base_category(bmi):
    for limit, name in CATEGORIES:
        if bmi < limit:
            return name
    return "ожиріння 3 ступеня"


def get_category(bmi, age, sex):
    category = base_category(bmi)
    if age >= SENIOR_AGE and 25 <= bmi < 30:
        return "норма для літнього віку"
    if age < ADULT_AGE and bmi < 18.5:
        return category + (" (хлопець)" if sex == "m" else " (дівчина)")
    return category


def ideal_weight(height):
    h = height / 100
    return round(18.5 * h * h, 1), round(24.9 * h * h, 1)


def main():
    if len(sys.argv) < 5:
        print("використання: python bmi.py вага_кг зріст_см вік стать(m/f)")
        return
    weight = float(sys.argv[1])
    height = float(sys.argv[2])
    age = int(sys.argv[3])
    sex = sys.argv[4]
    if weight <= 0 or height <= 0:
        print("вага і зріст мають бути більше нуля")
        return
    bmi = calc_bmi(weight, height)
    category = get_category(bmi, age, sex)
    low, high = ideal_weight(height)
    print("ІМТ:", bmi)
    print("Категорія:", category)
    print("Нормальна вага для зросту:", low, "-", high, "кг")


if __name__ == "__main__":
    main()
