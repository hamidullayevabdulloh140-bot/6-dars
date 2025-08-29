import json

with open('email.json', 'r') as file:
    data = json.load(file)

if 'email' in data and '@' not in data['email']:
    raise Exception("email noto‘g‘ri")

print("Email to‘g‘ri:", data['email'])
