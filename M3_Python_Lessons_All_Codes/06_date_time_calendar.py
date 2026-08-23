# M3 Lesson 6 - Date, Time and Calendar Module

import datetime
import calendar


# Current date and time
now = datetime.datetime.now()
print("Current date and time:", now)


# Current date
today = datetime.date.today()
print("Today's date:", today)


# Get individual parts
print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)


# Create a specific date
birthday = datetime.date(2010, 5, 15)
print("Birthday:", birthday)


# Difference between two dates
difference = today - birthday
print("Days between dates:", difference.days)


# Calendar for a month
year = 2026
month = 8

print(calendar.month(year, month))


# Check leap year
print("Is leap year?", calendar.isleap(year))
