
with open("source.txt","r") as file:
    a=file.read()
    n=a.split()
    print(n)


with open("even.txt","w") as file:
    for i in n:
        if int(i)%2==0:
            file.write(i)

with open("odd.txt","w") as file:
    for i in n:
        if int(i)%2!=0:
            file.write(i)


