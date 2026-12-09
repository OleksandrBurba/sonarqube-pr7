# Калькулятор ІМТ + SonarQube

ПР7 з АПРПЗ, варіант 6. Бурба Олександр, З-41.

Рахує індекс маси тіла, категорію і нормальну вагу для зросту.

```
python bmi.py 82 180 19 m
```

## Що було спочатку

Першу версію написав "в лоб": функція `get_category` була з купою вкладених if/else, ще й з гілками, які роблять одне й те саме. Плюс невикористана змінна, зайвий import і дубль у `ideal_weight`. Якщо передати зріст 0, програма падала з ZeroDivisionError.

Sonar показав 4 проблеми:
- 2 баги: if, у якого обидві гілки однакові (рядки 38 і 55);
- Cognitive Complexity у `get_category` 57, а дозволено 15;
- невикористана змінна `unused_total`.

Стандартний профіль Sonar way для Python правило про складність не вмикає, тому я скопіював його у свій профіль "Burba PR7" і увімкнув S3776, S1481 і ще кілька.

## Що виправив

- категорії тепер у списку `CATEGORIES` (межа і назва), `base_category` просто йде по ньому циклом;
- окремі випадки (підлітки і люди від 65) перевіряються двома if у `get_category`;
- `ideal_weight` без дублювання і без зайвого параметра `sex`;
- прибрав зайву змінну і import, додав перевірку, що вага і зріст більше 0;
- дописав тести на pytest, бо quality gate падав через 0% покриття нового коду.

Після цього: 0 багів, 0 code smells, складність 13 на весь файл, покриття 97.6%, quality gate Passed.

## Як запустити аналіз

```
docker run -d --name sonarqube -p 9000:9000 sonarqube:community
python -m coverage run -m pytest
python -m coverage xml
docker run --rm -e SONAR_HOST_URL=http://host.docker.internal:9000 -e SONAR_TOKEN=<токен> -v "${PWD}:/usr/src" sonarsource/sonar-scanner-cli
```

Токен робиться в SonarQube: My Account > Security > Generate Token. Налаштування проєкту в `sonar-project.properties`.

Скріни до і після лежать у `screenshots`.
