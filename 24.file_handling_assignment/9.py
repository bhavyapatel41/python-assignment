with open("source.txt","r") as file:
    a=file.read()

with open("destination.txt","w") as file:
    file.write(a)

     