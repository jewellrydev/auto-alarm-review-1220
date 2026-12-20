import os

LINE = "Five stars: its 6:30 shriek made my cat file a noise complaint, so now she wakes me at 6:29 just to watch it fail."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
print(len(LINE))
