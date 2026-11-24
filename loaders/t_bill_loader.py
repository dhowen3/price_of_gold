import csv

d = dict()
with open('DGS3MO.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',', quotechar='|')
    for row in reader:
        year = row[0][:4]
        month = row[0][5:7]
        day = row[0][8:10]
        if month not in ["01","04","07","10"] or year < "1990": continue
        print(row)
        if len(row) <= 1 or row[1] == "": continue
        if ""+year+"-"+month not in d.keys():
            d[year+"-"+month] = row
            print("write")
        elif day < d[year+"-"+month][0][8:10]:
            d[year+"-"+month] = row
            print("write")
with open('t-bill-loaded.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
    writer.writerow(['date,3 month t-bill interest rate'])
    for key in sorted(d.keys()):
        writer.writerow(d[key])

