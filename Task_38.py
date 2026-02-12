'''
38. File Last Modified Info

Write a Python program to get the last modified information of a file.
'''

# with open("modi.txt" , 'w') as f:
#     f.write("Hello World")

import os , datetime
file = "C:/desktop/Himanshu/modi.txt"
check = os.path.getmtime(file)
final = datetime.datetime.fromtimestamp(check)
print(final)