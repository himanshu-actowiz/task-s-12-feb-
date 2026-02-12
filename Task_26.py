'''
26. Six Months Later

Write a Python program that calculates the date six months from the current date using the datetime module
'''
import datetime


current_date = datetime.date.today()
print(current_date)
update_date = current_date + datetime.timedelta(6*365//12)
print(update_date)
