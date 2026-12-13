"""Write, read, and append lines in a text file."""
lines = ["Python is easy", "Data analysis is useful", "Lists are versatile", "Functions improve reuse", "Practice makes progress"]
with open("notes.txt", "w", encoding="utf-8") as file:
    for line in lines:
        file.write(line + "\n")

with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.read(), end="")

with open("notes.txt", "r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(f"{number}: {line.strip()}")

with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("NumPy handles arrays\n")

with open("notes.txt", "r", encoding="utf-8") as file:
    all_lines = file.readlines()
word_count = sum(len(line.split()) for line in all_lines)
print(f"Lines: {len(all_lines)} | Words: {word_count}")
