import sys
import asyncio
from ollama import AsyncClient
print(sys.version)

model = "mistral"

async def chat(question):
  message = {'role': 'user', 'content': question}

  async for part in await AsyncClient().chat(model=model, messages=[message], stream=True):
    print(part['message']['content'], end='', flush=True)

def run():
    while True:
        user_input = input("What is the question?: ")

        if user_input.lower() == "exit":
            print("bye bye")
            break
        else:
            asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
            asyncio.run(chat(user_input))
            print('\n')

if __name__ == "__main__":
    run()
