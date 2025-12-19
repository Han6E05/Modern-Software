# Day 4 — CSV parser: filter & write JSONL
#
# Goal: read a CSV, filter rows by a condition, write results as JSON Lines (.jsonl). Use only stdlib (csv, json).
# Difficulty: Easy — 45 min
#
# Problem: given people.csv with columns name,age,city, create adults.jsonl containing rows where age >= 18 as JSON objects.


import csv, json

def filter_adults(csv_path, out_path):
    file = csv.reader(open(csv_path))
    result = []
    pass_once = True
    for row in file:
        if pass_once:
            pass_once = False
            continue
        if int(row[1]) > 18:
            result.append(row)
    csv.writer(open(out_path, 'w')).writerows(result)
    return result


csv_text = "name,age,city\nAlice,30,Paris\nBob,17,London\n"
with open('tmp_people.csv','w', encoding='utf-8') as f:
    f.write(csv_text)
filter_adults('tmp_people.csv','tmp_adults.jsonl')
with open('tmp_adults.jsonl') as f:
    lines = f.read().strip().splitlines()
assert len(lines) == 1
print("Day4 OK")

