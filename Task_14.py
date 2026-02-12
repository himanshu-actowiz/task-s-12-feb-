'''
14. First Monday Finder

Write a Python program to find the date of the first Monday of a given week.

Sample Year and week : 2015, 50
Expected Output : Mon Dec 14 00:00:00 2015
'''
import datetime

year = int(input("Enter a YEAR : "))
week = int(input("Enter a WEEK NUMBER : "))

find = f"{year} {week} 1"
final = datetime.datetime.strptime(find,"%Y %W %w")
print(final)
