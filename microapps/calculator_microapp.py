#todo : add an "ans" feature and possibly more

def calculation(usr):
    while True:
        print("What calculation do you want to do? (+, -, *, /, ^)?")
        print("Format it in <first number> <space> <operation> <space> <second number>\n")
        calculateds = input(f"{usr}@pyggy:~$ ")
        calculated = calculateds.split()
        try:
            if calculated[1] == "+":
                print(float(calculated[0])+float(calculated[2]), " is the answer\n")
                break
            elif calculated[1] == "-":
                print(float(calculated[0])-float(calculated[2]), " is the answer\n")
                break
            elif calculated[1] == "*":
                print(float(calculated[0])*float(calculated[2]), " is the answer\n")
                break
            elif calculated[1] == "/":
                print(float(calculated[0])/float(calculated[2]), " is the answer\n")
                break
            elif calculated[1] == "^":
                print(float(calculated[0])**float(calculated[2]), "is the answer\n")
                break
            else:
                print("Not a recognised operation")
        except IndexError:
            print("You are missing an operation or number!\n")
        except ZeroDivisionError:
            print("Can't divide by zero\n")