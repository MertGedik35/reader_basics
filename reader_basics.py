import csv

with open ('people.csv','r' ,encoding="utf-8", newline='') as csvfile:
    reader = csv.reader(csvfile)

    for row in reader:
        print(row)