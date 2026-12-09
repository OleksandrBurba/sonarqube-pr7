import sys
import math


def calc_bmi(weight, height):
    h = height / 100
    bmi = weight / (h * h)
    return round(bmi, 1)


def get_category(bmi, age, sex):
    result = ""
    if bmi < 16:
        if age < 18:
            result = "виражений дефіцит маси (підліток)"
        else:
            result = "виражений дефіцит маси"
    else:
        if bmi < 18.5:
            if age < 18:
                if sex == "m":
                    result = "недостатня маса (хлопець)"
                else:
                    result = "недостатня маса (дівчина)"
            else:
                result = "недостатня маса"
        else:
            if bmi < 25:
                if age >= 65:
                    result = "норма (для літніх можна трохи більше)"
                else:
                    result = "норма"
            else:
                if bmi < 30:
                    if age >= 65:
                        result = "норма для літнього віку"
                    else:
                        if sex == "m":
                            result = "надлишкова маса"
                        else:
                            result = "надлишкова маса"
                else:
                    if bmi < 35:
                        result = "ожиріння 1 ступеня"
                    else:
                        if bmi < 40:
                            result = "ожиріння 2 ступеня"
                        else:
                            result = "ожиріння 3 ступеня"
    return result


def ideal_weight(height, sex):
    h = height / 100
    if sex == "m":
        low = 18.5 * h * h
        high = 24.9 * h * h
        return round(low, 1), round(high, 1)
    else:
        low = 18.5 * h * h
        high = 24.9 * h * h
        return round(low, 1), round(high, 1)


def main():
    if len(sys.argv) < 5:
        print("використання: python bmi.py вага_кг зріст_см вік стать(m/f)")
        return
    weight = float(sys.argv[1])
    height = float(sys.argv[2])
    age = int(sys.argv[3])
    sex = sys.argv[4]
    unused_total = weight + height
    bmi = calc_bmi(weight, height)
    category = get_category(bmi, age, sex)
    low, high = ideal_weight(height, sex)
    print("ІМТ:", bmi)
    print("Категорія:", category)
    print("Нормальна вага для зросту:", low, "-", high, "кг")


if __name__ == "__main__":
    main()
