import csv

with open('data.csv') as f:
    reader=csv.reader(f)
    
   # for row in reader:
       # print(row)
        

import pandas as pd

data=pd.read_csv('data.csv')

print(data.head(10))


# writing

new_list=[['apple','oranges','bananas'],[20,30,40]]

with open('dummy.csv','w',newline='')as csv_file:
    writer=csv.writer(csv_file,delimiter=',')
    for fruit in new_list:
        writer.writerow(fruit)

