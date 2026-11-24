import csv

d = dict()
with open('vix-index-monthly.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',', quotechar='|')
    counter = 0
    for row in reader:
        if counter == 0: 
            counter += 1
            continue
        #print(row)
        year = row[0][-2:]
        if year[0] == "9": year = "19" + year
        else: year = "20" + year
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

with open('vix-loaded.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
    writer.writerow(['date,vix close'])
    for key in sorted(d.keys()):
        writer.writerow([key,d[key]])
