import json

def soni(qiymat, kutilgan_tur):
    return isinstance(qiymat, kutilgan_tur)

try:
    with open("prodect.json", "r") as file:
        data = json.load(file)

    for mahsulot in data:
        nomi = mahsulot.get("name", "NOMA'LUM")
        narx = mahsulot.get("price")

        if not soni(narx, (int, float)):
            print(f"Xatolik: '{nomi}' mahsulotida 'price' noto‘g‘ri yoki mavjud emas = {narx}")
        else:
            print(f"{nomi} = {narx} so‘m")

except FileNotFoundError:
    print("Xatolik: 'prodect.json' fayli topilmadi. Fayl nomi va joylashuvini tekshiring.")

except json.JSONDecodeError:
    print("Xatolik: JSON fayl ichidagi ma’lumot noto‘g‘ri formatda.")

except Exception as e:
    print(f"Kutilmagan xatolik yuz berdi: {e}")
