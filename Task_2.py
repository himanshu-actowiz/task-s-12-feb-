#2. Leap Year Checker
# Write a Python program to determine whether a given year is a leap year.
while True:
    year = int(input("Enter a YEAR : "))
    if year %100 != 0 and year %4 == 0 or year %400 == 0:
        print(f"{year} : is a Leap Year")
    else:
        print(f"{year} : Not Leap Year")

