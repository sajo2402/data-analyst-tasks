"""Read a score file while safely skipping bad values and missing files."""
# Invalid and empty lines count as skipped records.
def read_scores(path):
    valid = []
    skipped = 0
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                text = line.strip()
                try:
                    if text == "":
                        raise ValueError
                    valid.append(int(text))
                except ValueError:
                    skipped += 1
        average = sum(valid) / len(valid) if valid else 0
        print(f"Valid: {valid} | Average: {average:.2f} | Skipped: {skipped}")
    except FileNotFoundError:
        print(f"File not found: {path}")
    finally:
        print("Done reading")

with open("scores.txt", "w", encoding="utf-8") as file:
    file.write("80\n90\nabc\n75\n60\n\n")
read_scores("scores.txt")
read_scores("missing_scores.txt")
