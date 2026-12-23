import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write('I resolved to read more this year, so I read the pizza menu twice before ordering.')
