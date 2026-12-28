
from pathlib import Path


def readfileandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i, items in enumerate(items):
        print(f"{i+1} : {items}")
def createFile():
    try:
        readfileandfolder()
        name = input("please tell your file name :- " )
        p = Path(name)
        if not p.exists():
            with open(p,'w') as fs:
                data = input("what you want to write in this file:-  ")
                fs.write(data)
        else:
            print("this file exists")
            
        print(f"file created successfully")
    except Exception as err:
        print(f"An error occured as {err}")

#read function started
def readfile():
    




print("press 1 for creating file")
print("press 2 for reading file")
print("press 3 for updating file")
print("press 4 for deleting file")

check = int(input("please tell your response : - "))
if check ==1 :
    createFile()
if check ==2:
    readfile()