import json

try:
    with open('users.json', 'r') as file:
        data = json.load(file)
        print("JSON ma'lumot (dictionary holatida):")
        print(data)

except json.JSONDecodeError:
    print("Xatolik: 'users.json' fayli bo‘sh yoki noto‘g‘ri JSON formatda.")
except :
    print("Xatolik: 'users.json' fayli topilmadi.")


 