def count_groups(lst):
    counts = {}
    for item in lst:
        counts[item] = counts.get(item,0) + 1
    return counts
sample = [
    "error",
    "warning",
    "info",
    "debug",
    "error",
    "warning",
    "error"
]
result = count_groups(sample)
if not result:
    print("No groups found")
else:
    print(result)