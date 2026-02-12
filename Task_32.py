'''32. Days Between Two Dates

Write a Python program to calculate the number of days between two dates.
'''
import datetime

date1 = datetime.date(2016,10,12)
date2 = datetime.date(2015,12,10)

re = date1-date2
print(re)

