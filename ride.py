choice = int(input("Enter Your Choice:\n1.car\n2.bike\n"))
if choice == 1:
    choice2 = int(input("choose the car you want:\n1.bugatti\n2.rolls royce\n"))
    if choice2 == 1:
        print("your bugatti is all set")
    elif choice2 == 2:
        print("your rolls royce is all set")
    else:
        print("Invalid Choice")
elif choice == 2:
    choice3 = int(input("choose your bike\n1.R15\n2.ZX10R\n"))
    if choice3 == 1:
        print("your R15 is all set for the ride")
    elif choice3 == 2:
        print("your ZX10R is all set for the ride")
    else:
        print("invalid bike selected")
else:
    print("Invalid choice of vehicle")
        