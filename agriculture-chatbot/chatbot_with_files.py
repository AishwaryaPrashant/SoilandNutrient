
# Part 1: Setup and files

import os
import glob
import pandas as pd
from groq import Groq
from dotenv import load_dotenv

# Load API key
load_dotenv()

APIkey = os.getenv("GROQ_API_KEY")

if not APIkey:
    raise ValueError("GROQ_API_KEY was not found.")

client = Groq(api_key=APIkey)


# Block 1: Read the Markdown reports

reports = ""

for file in glob.glob("knowledge/*.md"):
    with open(file, encoding="utf-8") as f:
        reports += "\n\n" + f.read()

print(len(reports), "characters loaded")


# Block 2: Read CSV and calculate summary

data = pd.read_csv("data/agricultural_data.csv")

data = data.drop_duplicates()

summary = data.describe().to_string()

print(summary)


# Part 2: System message and loop

# Block 3: Put both into the system message

messages = [
    {
        "role": "system",
        "content": (
            "You are an agricultural expert. "
            "Give short, simple and practical answers. "
            "Answer only from the reports and data "
            "summary below. If the answer is not there, "
            "say: 'Our data does not answer this.'"
            "\n\nREPORTS:\n" + reports +
            "\n\nDATA SUMMARY:\n" + summary
        )
    }
]


# Chatbot loop

while True:

    x = input("YOU: ")

    if x.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": x
    })

    output = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )

    answer = output.choices[0].message.content

    print("AGRICULTURE AI:", answer)

    messages.append({
        "role": "assistant",
        "content": answer
    })
