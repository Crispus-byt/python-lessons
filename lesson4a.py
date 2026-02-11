# nested if--having another if inside an if statement

age=float(input("Enter age:"))

weight=float(input("Enter weight:"))

if age>=18:
    if weight>=50:
        print("You can donate")
    else:
        print("You cannot donate")

else:
    print("You are underage")            