import csv

d = dict()
with open('gpr.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',', quotechar='|')
    counter = 0
    for row in reader:
        if counter == 0: 
            counter += 1
            continue
        month,day,year = row[0].split("/")
        if month not in ["1","4","7","10"] or year < "1990": continue
        if len(row[1]) == 0: continue
        if ""+year+month not in d.keys():
            d[year+month] = row[0:2]
        elif day < d[year+month][0][8:10]:
            d[year+month] = row[0:2]
        print(year,month,day)
        counter += 1

with open('gpr-loaded.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
    writer.writerow(['date,gpr'])
    for key in d.keys():
        writer.writerow(d[key])
