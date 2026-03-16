import requests

url = "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt"

response = requests.get(url)

with open('tiny_shakespear.txt', 'w', encoding='utf-8') as file:
    file.write(response.text)

with open('tiny_shakespear.txt', 'r', encoding='utf-8') as file:
    data = file.read()

print(f"Fist 10 character of the data: {data[:10]}")