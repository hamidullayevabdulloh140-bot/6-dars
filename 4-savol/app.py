import json

with open('data1.json', 'r') as file:
    data = json.load(file)

if 'age' in data and data['age'] < 0:
    raise ValueError("age noto‘g‘ri")

print("Fayldan olingan ma'lumotlar to‘g‘ri:", data)


