'''
50. Dates Between Two Dates

Write a Python program to get a list of dates between two dates.
'''
import datetime
from datetime import timedelta

date1 = datetime.date(2026,2,11)
date2 = datetime.date(2026,2,1)

list = (date1-date2).days

print(list)
for i in range(list):
    date1 -= timedelta(days=1)
    print(date1)
