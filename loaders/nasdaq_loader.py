import csv

d = dict()
with open('NASDAQ100.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',', quotechar='|')
    for row in reader:
        year = row[0][:4]
        month = row[0][5:7]
        day = row[0][8:10]
        if month not in ["01","04","07","10"] or year < "1990": continue
        if len(row[1]) == 0: continue
        if ""+year+month not in d.keys():
            d[year+month] = row
        elif day < d[year+month][0][8:10]:
            d[year+month] = row[0], row[1]
        print(year,month,day)

with open('nasdaq-loaded.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
    writer.writerow(['date,nasdaq_100'])
    for key in d.keys():
        writer.writerow(d[key])

