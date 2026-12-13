# Reads a text file line by line (create notes.txt next to this script first)
with open("notes.txt", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.strip())
