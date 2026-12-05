with open("input.txt", "r") as file:
    item_ids = [int(line) for line in file.read().split("\n")]

counts = {}

for item_id in item_ids:
    if item_id not in counts.keys():
        counts[item_id] = 0
    counts[item_id] += 1

most_freq_keys = sorted(counts.keys(), reverse=True, key=lambda x: counts[x])[:3]
result = 1

for key in most_freq_keys:
    result *= key

print(result)