import csv

data = [
    ["Month", "Count"],
    ["01", 5],
    ["02", 4],
    ["03", 5],
    ["04", 8],
    ["05", 3],
    ["06", 9],
    ["07", 12],
    ["08", 13],
    ["09", 9],
    ["10", 5],
    ["11", 5]
]

with open("ravies-20261128.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(data)