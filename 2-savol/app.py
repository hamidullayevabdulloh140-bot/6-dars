import json

try:
    with open('data.json', 'r') as file:
        data = json.load(file)
except json.JSONDecodeError:
    print("Xatolik: 'data.json' fayli bo‘sh yoki noto‘g‘ri formatda.")
except:
    print("Xatolik: 'data.json' fayli topilmadi.")
else:
    print("Fayldan muvaffaqiyatli o‘qildi:", data)
