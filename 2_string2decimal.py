import decimal
user_input = input("Enter a number : ")
#string to decimal change if possible
print("string in decimal :", decimal.Decimal(user_input))
print("type user_input : ", type(decimal.Decimal(user_input)))
