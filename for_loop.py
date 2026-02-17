name = input("enter Your Name:")
sub1 = int(input("Enter the marks of the sub1:"))
sub2 = int(input("Enter the marks of the sub2:"))
sub3 = int(input("Enter the marks of the sub3:"))
sub4 = int(input("Enter the marks of the sub4:"))

total = (sub1+sub2+sub3+sub4)/4

if total > 90:
    print("A grade")
if total < 90:
    print("B grade")
if total < 50:
    print("Fail")

print(name)
