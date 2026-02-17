import random

chars  = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

length = int(input("Enter the length of your password want to be \n"))

password = ""

for i in range(length):
    password += random.choice(chars)

print("Your password is "+ password)

