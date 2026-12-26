import os

LINE = "I'll close my eyes for exactly five minutes, then get up, shower, eat a real breakfast like a functioning adult, and still somehow leave ten minutes early."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
