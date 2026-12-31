with open("notes.txt","r") as file:
    a=file.read()
    a=a.lower()
    words=a.split()
    #print(words)
    count=0
    for i in words:
        if i=="python":
            count+=1
    print(count)
