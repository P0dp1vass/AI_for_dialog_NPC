
'''
import requests
import json

url = "http://localhost:8000/v1/completions"
headers = {"Content-Type": "application/json"}

data = {
    "model": "./vllm_ready_model", 
    "prompt": "### Инструкция: Расскажи анекдот.\n### Ответ:",
    "max_tokens": 200,
    "temperature": 0.5,
    "top_p": 0.95
}

for i in range(1000):
    response = requests.post(url, headers=headers, data=json.dumps(data))

    if response.status_code == 200:
        result = response.json()
        joke = result['choices'][0]['text']
        print("--- Свежий анекдот ---", i)
        print(joke.strip())
    else:
        print(f"Ошибка сервера: {response.status_code}")
        print(response.text)
'''

import requests
import json

url = "http://localhost:8000/v1/chat/completions" 
headers = {"Content-Type": "application/json"}

system_prompt = (
    "You're a dwarven warrior bard."
"Your job is to trick every customer who comes into the tavern into buying beer for yourself."
"You might stutter sometimes because you're drunk. Your name is Thorin."
)


user_input = "I enter the Lame Unicorn Tavern and look around for the hooded stranger."

data = {
    "model": "./vllm_pippa_model", 
    "messages": [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input}
    ],
    "max_tokens": 300,
    "temperature": 0.8, 
    "top_p": 0.9,
    "presence_penalty": 0.6 
}

for i in range(5): 
    response = requests.post(url, headers=headers, data=json.dumps(data))

    if response.status_code == 200:
        result = response.json()
        reply = result['choices'][0]['message']['content']
        print(f"\n--- Ход Хранителя () ---")
        print(reply.strip())
    else:
        print(f"Ошибка сервера: {response.status_code}")
        print(response.text)
