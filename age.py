from datetime import datetime, date

user_input = input(f"Enter the date in the format DD-MM-YYY:")

# Converts input date to workable format.
input_date = datetime.strptime(user_input, "%d-%m-%Y").date()
today = date.today()

# Finds the difference in the years.
age = today.year - input_date.year

# Since only the year matters in the above calculation, we need to check whether the date has passed to assess if person has had their birthday this year.
if ((today.month, today.day) < (input_date.month, input_date.day)):
    age -= 1

print(age)
