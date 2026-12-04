import random

def getrandnum(usr):
    while True:
        print("")
        print("Choose the two parameters")
        notparameters = input(f"{usr}@pyggy:~$ ")
        parameters = notparameters.split()
        try:
            print("Your number is ", random.randint(int(parameters[0]), int(parameters[1])))
            break
        except IndexError:
            print("Not enough parameters!")
        except ValueError:
            print("The first number must be smaller than the second or you inputed a string")
        except TypeError:
            print("Must be two integers!")