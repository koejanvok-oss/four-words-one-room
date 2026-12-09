import os

TEXT = 'Sister\'s wedding, mic in hand for the toast. "To my sister, and her first husband\u2014 sorry, her husband. Her only husband."'

def main():
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
