import csv

d = dict()
with open('wti_spot_oil_price.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',', quotechar='|')
    for row in reader:
        #print(row)
        if len(row) <=1: continue
        if row[0] == "Year": continue
        year = row[0]
        if year < "1990": continue
        jan = row[1]
        apr = row[4]
        jul = row[7]
        octo = row[10]
        d[year+"-01"]=jan
        d[year+"-04"]=apr
        d[year+"-07"]=jul
        d[year+"-10"]=octo
with open('oil-loaded.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
    writer.writerow(['date,wti spot oil price'])
    for key in d.keys():
        writer.writerow([key, d[key]])

