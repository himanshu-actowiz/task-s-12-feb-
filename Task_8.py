'''
Date to Midnight Datetime

Write a Python program to convert the date to datetime (midnight of the date) in Python.

Sample Output : 2015-06-22 00:00:00
'''
import datetime
day = datetime.datetime.now()
print(day)
update = day.replace(hour=0,minute=0,second=0,microsecond=0)
print(update)