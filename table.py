user_input = input("Enter a number")

for i in range(1, 11):
    user_number = int(user_input)
    result = user_number * i
    print(f"{user_number} * {i} = {result}")