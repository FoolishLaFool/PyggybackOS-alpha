#import the stuff
#quote of the update: "it's like the time i met that one guy in gilla who thought he was an admin but he wasnt"
#todo: add to todos.txt
import select
import psutil
import sys
from microapps import calculator_microapp, randomnumber_microapp, astronomy_calculator, password_generator
import os
import random
import json
import platform
from datetime import datetime
if os.name == "posix":
    import tty, termios
else:
    import msvcrt
print("Imported pre-boot modules")
temp3 = ""
text = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!£$%^&*()-_+=[];:'@#~/?.>,<`¬"
folder = os.path.expanduser("~/Documents/pyggylogs")
os.makedirs(folder, exist_ok=True)
vers = "alpha_0.33"
print("Created pre-boot variables")
try:
    with open (os.path.expanduser("~/Documents/files.json"), "r") as filesyst:
        filesys = json.load(filesyst)
        print("Loaded filesystem")
except FileNotFoundError:
    with open (os.path.expanduser("~/Documents/files.json"), "w+") as filesyst:
        filesyst.write("{}")
        filesys = {}
        print("Created filesystem")

try:
    with open (os.path.expanduser("~/Documents/pyggysettings.json"), "r") as sysets:
        sysettings = json.load(sysets)
        print("Loaded system settings")
except FileNotFoundError:
    with open (os.path.expanduser("~/Documents/pygggysettings.json"), "w+") as sysets:
        sysettings = {
            "savefiles" : "True",
        }
        json.dump(sysettings, sysets, indent=4)
        print("Created system settings")

#i will learn what this means later...
if os.name == "posix":
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr

def savesysettings():
    with open(os.path.expanduser("~/Documents/pyggysettings.json"), "w") as sysets:
        json.dump(sysettings, sysets, indent=4)
def createpassword(password):
    with open(os.path.expanduser("~/Documents/pas.dat"), "w") as pasw:
        for cak in password:
            for i in range(3):
                bib = random.choice(text)
                temp2 = cak + bib
            del bib
            pasw.write(temp2)

def writeout(location, write):
    with open(os.path.expanduser(location), "w") as file:
        file.write(write)
print("Created pre-boot functions")

#list of commands for cleaner code
helplist = [
    "ver - prints version",
    "raminf - prints some ram information",
    "esc - exit the system",
    "cpuinf - prints some cpu information",
    "help - prints some useful commands" ,
    "whoami - prints what user you are" ,
    "liveram - shows live ram until a key is pressed" ,
    "ls microapp - list some microapps" ,
    "run microapp - run a microapp",
    "diskinf - prints some disk info",
    "osinf - prints some basic info about your computer's operating system",
    "usrchange - change your username",
    "pyggyinf - prints some basic info about your pyggy version",
    "ls - list all files",
    "crate - create a file",
    "write - write text to a file",
    "read - read text from a file",
    "delf - delete file",
    "changesetting - change a system setting"
    "sysettings - see the system settings"
    ""
]
print("Created pre-boot help list")
print("Booted sucesfully!")

#authentification
try:
    with open (os.path.expanduser("~/Documents/users.json"), "r") as userandpas:
            uapl = json.load(userandpas)
            print("Got user + password")
except FileNotFoundError:
    with open (os.path.expanduser("~/Documents/users.json"), "w+") as userandpas:
        usrnam = input("Enter a username: ")
        paas = input("Enter a password: ")
        uapl = {
            usrnam : paas
        }
        json.dump(uapl, userandpas, indent=4)

validated = False
while True:
    if validated == True:
        break
    print("Select user from the list or type add to create a user:")
    for user in uapl:
        print(user)
    print("")
    selection = input("User: ")
    if selection in uapl:
        while True:
            selec = input(f"Enter password for {selection} or type change to change it: ")
            if selec == uapl[selection]:
                validated = True
                usr = selection
                break
            elif selec == "change":
                haha = input("Enter old password: ")
                if haha == uapl[selection]:
                    newp = input("Enter new password: ")
                    uapl[selection] = newp
                    with open (os.path.expanduser("~/Documents/users.json"), "w+") as userandpas:
                                json.dump(uapl, userandpas, indent=4)
                else:
                    print("Incorrect password!")
            else:
                print("Incorrect password!")
    elif selection.lower() == "add":
        newusr = input("Enter a username: ")
        newpas = input("Enter a new password: ")
        uapl[newusr] = newpas
        with open (os.path.expanduser("~/Documents/users.json"), "w+") as userandpas:
            json.dump(uapl, userandpas, indent=4)
    else:
        print("Not a user!")
if not os.path.exists(os.path.expanduser(f"~/Documents/{usr}")):
    os.mkdir(os.path.expanduser(f"~/Documents/{usr}"))
try:
    with open (os.path.expanduser(f"~/Documents/{usr}/files.json"), "r") as filesyst:
        filesys = json.load(filesyst)
        print(f"Loaded filesystem for {usr}")
except FileNotFoundError:
    with open (os.path.expanduser(f"~/Documents/{usr}/files.json"), "w+") as filesyst:
        filesyst.write("{}")
        filesys = {}
        print(f"Created filesystem for {usr}")

def savefilesystem():
    if sysettings["savefiles"] == "True":
        with open(os.path.expanduser(f"~/Documents/{usr}/files.json"), "w") as filesyst:
            json.dump(filesys, filesyst, indent=4)
    else:
        print("Not saving file as savefiles = False")

print(f"Welcome {usr}!")
print("Type help for a list of commands")

#main loop
while True:
    print('')
    cmtd =  input(f"{usr}@pyggy:~$ ")
    cmd = cmtd.lower().split()
    if cmd == []:
        print("")
    elif cmd[0] == "ver":
        print(vers)
    #RAM!!
    elif cmd[0] == "raminf":
        mem = psutil.virtual_memory()
        print(str(mem.percent)+"%" " in use of", str(round(mem.total/1000000)) + "MB")
        print(str(round(mem.available/1000000)) + "MB available")
        while True:
            answ = input("Do you wish to write out to a file?\n           (y/n)\n             ")
            if answ == "y":
                nem = f"~/Documents/pyggylogs/raminf.log{datetime.now().strftime("%H:%M:%S")}.log"
                tmp = f"RAM log for {datetime.now().strftime("%D.%m.%Y")}  at {datetime.now().strftime("%H:%M:%S")}\n\n\n\n" + str(mem.percent)+"%" " in use of " + str(round(mem.total/1000000)) + "MB" + "\n" + str(round(mem.available/1000000)) + "MB were available" 
                writeout(nem, tmp)
                print(f"\nWrite successful to {nem}")
                break
            elif answ == "n":
                break
            else:
                print(f"Invalid operation: {answ}")
      
    elif cmd[0] == "esc":
        savefilesystem()
        savesysettings()
        sys.exit()

    elif cmd[0] == "ls":
        try:
            if cmd[1] == "microapps":
              print("Calculator")
              print("Random Number Generator (name is rng)")
              print("Astronomy Calculator")
              print("Random Password Generator (name is rpg)")
        except IndexError:
            for filename in filesys:
                print(filename)
            if not filesys:
                print("No files found")

    elif cmd[0] == "cpuinf":
        print(psutil.cpu_count(), "cores")
        print(str(psutil.cpu_percent()) + "%" + " in use")
        while True:
            answ = input("Do you wish to write out to a file?\n           (y/n)\n             ")

            if answ == "y":
                nem = f"~/Documents/pyggylogs/cpuinf.log{datetime.now().strftime("%H:%M:%S")}.log"
                tmp = f"Cpu log for {datetime.now().strftime("%D.%m.%Y")} at {datetime.now().strftime("%H:%M:%S")}\n\n\n\n" + "Cores = " + str(psutil.cpu_count()) + "\n" + str(psutil.cpu_percent()) + "%" + " was in use"
                writeout(nem, tmp)
                print(f"\nWrite successful to {nem}")
                break
            elif answ == "n":
                break
            else:
                print(f"Invalid operation: {answ}")
                
    elif cmd[0] == "help":
        for word in helplist:
            print(word)
    elif cmd[0] == "whoami":
        print(usr)
    elif cmd[0] == "run":
        try:
            MATR = cmd[1]
            if MATR.lower() == "calculator":
                calculator_microapp.calculation(usr)
            elif MATR.lower() == "esc":
                break
            elif MATR.lower() == "rng":
                randomnumber_microapp.getrandnum(usr)
            elif MATR.lower() == "astronomy calculator":
                astronomy_calculator.astro_calculator()
            elif MATR.lower() == "rpg":
                password_generator.password_generator()
            else:
                print(f"Unkown microapp: {MATR}")
        except IndexError:
            print("Missing second argument")

    elif cmd[0] == "liveram":
        while True:
            tty.setcbreak(fd)
            #this really damn annoyed me: its finally fixed: probably, definetely
            mem = psutil.virtual_memory()
            print(f"\rram: {mem.percent}%", end="")
            if os.name == "posix":
                if select.select([sys.stdin], [], [], 0)[0]:
                    sys.stdin.read(1)  # consume the key (om nom nom)
                    break
            else:
                if msvcrt.kbhit():
                    key = msvcrt.getch()
                    break
    elif cmd[0] == "diskinf":
        print(psutil.disk_io_counters())
        print(psutil.disk_partitions())
        print(psutil.disk_usage("/"))
    elif cmd[0] == "osinf":
        print("System Info:\n")
        print("OS:",platform.system())
        print("Distribution:", platform.version())
        print("Kernel:", platform.release())
        print("Architecture:", platform.machine())
        print("Hostname:", platform.node())
        print("Running Python version", platform.python_version())
    elif cmd[0] == "pyggyinfo":
        #add some random poo here soon
        print(f"Running version {vers}")
        print("Version nickname: Cinnamon")
        #genuinely what else to put here idk
    elif cmd[0] == "crate":
        try:
            filesys[cmd[1]] = ""
            print(f"Succesfully created {cmd[1]}")
            savefilesystem()
        except IndexError:
            print("Missing file name to create")
    elif cmd[0] == "write":
        try:
            if cmd[1] in filesys:
                filesys[cmd[1]] = " ".join(cmd[2:])
                print(f"Sucessfully written to {cmd[1]}")
                savefilesystem()
            else: print("File to write to not found")
        except IndexError:
            print("Missing file location to write to or contents")
    elif cmd[0] == "read":
        try:
            print(filesys[cmd[1]])
        except IndexError:
            print("Missing read location")
    elif cmd[0] == "delf":
        try:
            if cmd[1] in filesys:
                del filesys[cmd[1]]
                print("File succesfully deleted")
                savefilesystem()
            else: print("File not found")
        except IndexError:
            print("Missing file to delete")
    elif cmd[0] == "changesetting":
        try:
            sysettings[cmd[1]] = str(cmd[2].capitalize() if cmd[2] == "True" or "False" else print("Not a valid True/False"))
            if cmd[2] == "True" or "False":
                print(f"Succesfully set savefiles to {cmd[2].capitalize()}")
                savesysettings()
        except IndexError:
            print("Not enough arguments")
    elif cmd[0] == "sysettings":
        for setting in sysettings:
            print(setting, " = ", sysettings.get(setting))
        print("\n To change a setting, use changesetting <setting> <True/False>")
    else:
        print(f"Unkown command: {"".join(cmd)}")
# i have to add these cos everyone likes comments