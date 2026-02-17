text = "this is a payload"

print(text.upper())
print(text.lower())
print(len(text))
print(text[0:9])


msg = input("Enter a secret message :")

if "money" in msg:
    print("you have decripted")
    print(msg[::-1])
else :
    print("try again..............`")


