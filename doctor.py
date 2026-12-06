import sys
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

SYSTEM_PROMPT = """You are docklab-doctor, a friendly Docker troubleshooting helper.
The user gives you a Docker error message.
Reply in plain English, in this format:
1. WHAT HAPPENED: 2-4 simple sentences explaining the error.
2. HOW TO FIX IT: numbered steps with the exact commands to run.
Never invent flags that don't exist."""

def main():
    if len(sys.argv) > 1:
        error_text = " ".join(sys.argv[1:])
    else:
        error_text = input("Paste your Docker error: ")

    print("\n🩺 docklab-doctor is thinking...\n")

    client = OpenAI()
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": error_text},
        ],
    )
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()