
with open("notes.txt","r") as file:
    a=file.readlines()
    print(a)

with open("clean.txt","w") as file:
    for i in a:
        print(i)
        if i.strip():
            file.write(i)

