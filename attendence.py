choice = input("do you have a medical reason?(yes/no)")
if choice == 'yes':
    print("you are allowed for the exam")
else:
    attendence = int(input("enter your attendence:"))
    if attendence<80:
        print("sorry but you are not allowed for the exam")
    else:
        print("you are allowed for the exam")