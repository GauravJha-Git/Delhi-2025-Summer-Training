a=500
years = a//365 #gives the number of complete years(the quotient before decimal)
months = (a % 365) // 30 # gives the number of complete months after removing complete years(modulo gives a reminder which is then divided by 30 and we get number of months)
weeks = ((a % 365) % 30) // 7 # gives the number of complete weeks after removing complete years and months
days = ((a % 365) % 30)%7 # gives the remaining days after removing complete years and months(the reminder gives the remaining days)
print(f"{years} years, {months} months, {weeks} weeks, {days} days")
