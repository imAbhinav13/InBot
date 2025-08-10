import os, json
from dotenv import load_dotenv

def main():
    load_dotenv()
    bot = os.getenv("BOT_NAME", "Veena")
    print(f"{bot} CLI scaffold ready. Next step: add utils and call_flow.")
    print("Run tests later with: pytest -q")

if __name__ == "__main__":
    main()
