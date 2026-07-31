from pathlib import Path
import os
def readfileandfolder():
    # name = input("Enter the name of the file or folder: ")
    path = Path('') 
    items = list(path.rglob('*'))  # rglob() method is used to recursively search for files and directories in the specified path. The '*' wildcard is used to match all files and directories.
    for i, items in enumerate(items): # enumerate() function is used to loop through the items and get the index of each item. The index is stored in the variable i and the item is stored in the variable items.
        print(f"{i+1}: {items}") # f-string is used to format the output. The index and the item are printed in the format "index: item". 


def createfile():
    try:
        readfileandfolder()
        name = input("Enter the name of the file: ")
        p = Path(name)

        if not p.exists():
            with open(p, 'w') as fs:  # fs -> file stream, 'w' - > write mode, if the file does not exist, it will be created. If the file already exists, it will be overwritten.
                data = input("Enter the data to write to the file: ")
                fs.write(data) # write() method is used to write the specified string to the file. If the file already exists, it will be overwritten. If the file does not exist, it will be created.
            print(F"FILE CREATED SUCCESSFULLY: {name}") # f-string is used to format the output. The name of the file is printed in the format "FILE CREATED SUCCESSFULLY: name".
        else:
            print("File already exists.")

    except Exception as err:
        print("Error:", err) # If there is an error, it will be caught and the error message will be printed.


def readfile():
    try:
        readfileandfolder()
        name = input("Enter the name of the file: ")
        p = Path(name)
        if p.exists() and p.is_file(): # is_file() method is used to check if the path is a file. If the path is a file, it will return True. If the path is not a file, it will return False.
            with open(p, 'r') as fs:
                print(fs.read())
        else:
            print("File does not exist.")
        
    except Exception as err:
        print("Error:", err)

def updatefile():
    try:
        readfileandfolder()
        name = input("Enter the name of the file: ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("press 1 for changing the name of the file")
            print("press 2 for appending data to the file")
            print("press 3 for overriting the file")
            choice = int(input("Enter your choice: "))
            if choice == 1:
                new_name = input("Enter the new name for the file: ")
                p.rename(new_name)
                print(F"FILE RENAMED SUCCESSFULLY: {new_name}")
            elif choice == 2:
                with open(p, 'a') as fs: # 'a' -> append mode, if the file already exists, the new data will be added to the end of the file. If the file does not exist, it will be created.
                    data = input("Enter the data to append to the file: ")
                    fs.write(data)
                print(F"FILE UPDATED SUCCESSFULLY: {name}")
            elif choice == 3:
                with open(p, 'w') as fs: # 'w' -> write mode, if the file already exists, it will be overwritten. If the file does not exist, it will be created.
                    data = input("Enter the data to write to the file: ")
                    fs.write(data)
                print(F"FILE OVERWRITTEN SUCCESSFULLY: {name}")

        else:
            print("File does not exist.")
    except Exception as err:
        print("Error:", err)


def deletefile():
    try:
        readfileandfolder()
        name = input("Enter the name of the file: ")
        p = Path(name)
        if p.exists() and p.is_file():
            # p.unlink() # unlink() method is used to delete the file. If the file does not exist, it will raise an error.
            os.remove(p) # remove() method is used to delete the file. If the file does not exist, it will raise an error.
            print(F"FILE DELETED SUCCESSFULLY: {name}")
        else:
            print("File does not exist.")
    except Exception as err:
        print("Error:", err)







print("Press 1 to read the file")
print("Press 2 to write to the file")
print("Press 3 to append to the file")
print("Press 4 to delete the file")

check = int(input("Enter your number:"))

if check == 1:
    readfile()

if check == 2:
    createfile()

if check == 3:
    updatefile()

if check == 4:
    deletefile()