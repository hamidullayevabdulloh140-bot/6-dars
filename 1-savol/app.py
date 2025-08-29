import json

try:
    with open("data.json", "r") as file:
        data = json.load(file)
        print("Ma'lumotlar:", data)
except:
    print("File not found")
