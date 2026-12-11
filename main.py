import os

LINE = "Sorry I'm late — I was ready at eight, then remembered the meeting was at nine, so I sat down for just one minute."

os.umask(0o022)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
