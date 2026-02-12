'''
20. Third Tuesday Tester

Write a Python program to test the third Tuesday of a month.
'''
import datetime


year = int(input("Enter a YEAR : "))
month = input("Enter a MONTH : ")
week = int(input("Enter a WEEK NUMBER : "))

check = f"{year}{month}{week}2"
now = datetime.datetime.strptime(check,"%Y%B%W%w")
print(now)