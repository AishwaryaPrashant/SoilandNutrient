import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

APIkey = os.getenv("GROQ_API_KEY")

if not APIkey:
    raise ValueError("Key not found.")

client = Groq(api_key=APIkey)

# step 4 · system prompt and question
SYSTEM_PROMPT = ("You are an agricultural expert. "
 "Give short, simple and practical answers.")
x = input("YOU: ")
# step 5 · send to the language model
output = client.chat.completions.create(
 model="openai/gpt-oss-120b",
 messages=[
 {"role": "system",
 "content": SYSTEM_PROMPT},
 {"role": "user", "content": x}
 ]
)
# step 6 · extract and display
answer = output.choices[0].message.content
print("AGRICULTURE AI:", answer)



import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv() # load API key
APIkey = os.getenv("GROQ_API_KEY")
if not APIkey:
 raise ValueError("GROQ_API_KEY was not found. Check your .env file.")
client = Groq(api_key=APIkey) # connect to Groq
x = input("YOU: ") # receive a question
output = client.chat.completions.create(
 model="openai/gpt-oss-120b",
 messages=[
 {"role": "system",
 "content": "You are an agricultural expert. "
 "Give short, simple and practical answers."},
 {"role": "user", "content": x}
 ]
)
# Display the answer
print("AGRICULTURE AI:", output.choices[0].message.content)


#version 2
messages = [{"role": "system",
 "content": "You are an agricultural expert. ..."}]
while True:
    x = input("YOU: ")
    if x.lower() in ["exit", "quit"]:
        break
    messages.append({"role": "user", "content": x})
    output = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages)
    answer = output.choices[0].message.content
    print("AGRICULTURE AI:", answer)
    messages.append({"role": "assistant", "content": answer})