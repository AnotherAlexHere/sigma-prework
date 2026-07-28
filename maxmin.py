user_input = input(
    "Please provide a list of integers of the format [a,b,c,d,...] where a,b,c,d,... are integers:")

# Converts the user input into a list of integers.
user_input = user_input.replace("[", "")
user_input = user_input.replace("]", "")
user_input = user_input.split(",")
user_input = [int(num) for num in user_input]

# Performs the comparisons needed to get the min and max values
min_max = [user_input[0], user_input[0]]
for number in user_input:
    if number > min_max[1]:
        min_max[1] = number
    if number < min_max[0]:
        min_max[0] = number

print(min_max)
