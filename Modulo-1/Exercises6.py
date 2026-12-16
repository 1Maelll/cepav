numberYear = int(input("Enter a year: "))

if numberYear % 4 == 0 and numberYear % 100 != 0 or numberYear % 400 == 0:
    print (f"The year {numberYear} is a leap year.")
else:
    print (f"The year {numberYear} is not a leap year.")