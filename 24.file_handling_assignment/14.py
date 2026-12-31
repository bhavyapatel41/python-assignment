with open("marks.txt","r") as file:
    a=file.readlines()
    print(a)

with open("result.txt","w") as file:
    for i in a:
        if i.strip() !="":
            name,mark=i.split()
            mark=int(mark)
            if mark>=40:
                file.write(name+" Pass\n")
            else:
                file.write(name+" Fail\n")

