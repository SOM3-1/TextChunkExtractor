import re
from collections import defaultdict
from pathlib import Path

INPUT_FILE = "Your Text File.txt"
OUTPUT_DIR = Path("chunks")

date_pattern = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4}),\s+\d{1,2}:\d{2}\s+-\s+")
chunks = defaultdict(list)

current_key = None
preamble = []

with open(INPUT_FILE, "r", encoding="utf-8", errors="replace") as f:
    for line in f:
        m = date_pattern.match(line)
        if m:
            day, month, year = m.groups()
            month = int(month)
            year = int(year)
            half = "Jan-Jun" if month <= 6 else "Jul-Dec"
            current_key = (year, half)
            chunks[current_key].append(line)
        else:
            if current_key is None:
                preamble.append(line)
            else:
                chunks[current_key].append(line)

if preamble:
    if chunks:
        first_key = sorted(chunks.keys(), key=lambda x: (x[0], x[1]))[0]
        chunks[first_key] = preamble + chunks[first_key]
    else:
        chunks[(0, "All")] = preamble

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def sort_half(h):
    return 0 if h == "Jan-Jun" else 1

sorted_keys = sorted(chunks.keys(), key=lambda x: (x[0], sort_half(x[1])))

input_lines = 0
with open(INPUT_FILE, "r", encoding="utf-8", errors="replace") as f:
    for _ in f:
        input_lines += 1

output_lines = 0
created = []

for year, half in sorted_keys:
    if year == 0 and half == "All":
        filename = OUTPUT_DIR / "preamble.txt"
    else:
        filename = OUTPUT_DIR / f"{year}_{half}.txt"

    with open(filename, "w", encoding="utf-8", errors="replace") as out:
        out.writelines(chunks[(year, half)])

    created.append(filename.name)
    output_lines += len(chunks[(year, half)])

print("Split complete.")
print(f"Input lines:  {input_lines}")
print(f"Output lines: {output_lines}")
print("Match:", input_lines == output_lines)
print("\nCreated files:")
for name in created:
    print(name)
