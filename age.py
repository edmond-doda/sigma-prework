from datetime import datetime
today = datetime.now()
user_date = input('Enter a date in the format DD-MM-YYYY: ')
f_user_date = datetime.strptime(user_date, "%d-%m-%Y")

age = today.year - f_user_date.year
if f_user_date.month > today.month:
    age -= 1
elif f_user_date.month == today.month:
    if f_user_date.day > today.day:
        age -= 1

print(f'That date is {age} years away')
