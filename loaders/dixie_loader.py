import csv

d = dict()
with open('dixie.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',', quotechar='|')
    counter = 0
    for row in reader:
        year = row[1][:-1]
        close = row[5]
        if counter % 12 == 3: # oct
            d[year + "-10"] = close
        if counter % 12 == 6: # jul
            d[year + "-07"] = close
        if counter % 12 == 9: # apr
            d[year + "-04"] = close
        if counter % 12 == 0 and counter > 0: # jan
            d[year + "-01"] = close
        counter += 1

with open('dixie-loaded.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
    writer.writerow(['date,dixie close'])
    for key in sorted(d.keys()):
        writer.writerow([key,d[key]])
