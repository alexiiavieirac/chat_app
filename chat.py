# Smart and basic chat for asking and getting answers.

from openai import OpenAI 
import os

client = OpenAI(api_key=os.api_key)

def send_message(message, list_messages):
    list_messages.append(
        {"role": "user", "content": message}
    )

    answer = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages = list_messages
    )

    return answer["choices"][0]["message"]


list_messages = []
while True:
    prompt = input("Escreva sua mensagem aqui: ")
    
    if prompt == "Sair" or prompt == "sair":
        break
    else:
        answer = send_message(prompt, list_messages)
        list_messages.append(answer)
        print("Chat Answer: ", answer["content"])
