import os
import shutil

# The grader mounts /output read-only and runs as uid 65534: create it if
# missing, but never delete the directory itself -- clear only its contents.
os.makedirs("/output", exist_ok=True)

for name in os.listdir("/output"):
    path = os.path.join("/output", name)
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.remove(path)

entry = "Out of office till Monday. Prompt 10,000 asked me to plan a Roomba's wedding. A cheaper model covers. It already said yes for you."

assert 1 <= len(entry) <= 160, "entry must be 1-160 characters"
assert entry.strip() == entry, "entry must not be only whitespace"
assert "\n" not in entry, "entry must be a single line"

with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(entry)
