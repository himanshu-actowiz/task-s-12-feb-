'''
56. Time Components Fetcher

Write a Python program to get time values with components using local time and gmtime.
'''
import datetime

n = datetime.date.today()
re = n.timetuple()

print("tm_year : ",re.tm_year)
print("tm_mon : ",re.tm_mon)
print("tm_mday : ",re.tm_mday)
print("tm_hour : ",re.tm_hour)
print("tm_min : ",re.tm_min)
print("tm_sec : ",re.tm_sec)
print("tm_wday : ",re.tm_wday)
print("tm_yday : ",re.tm_yday)
print("tm_isdst : ",re.tm_isdst)




# for i in re:
#     print(i)
