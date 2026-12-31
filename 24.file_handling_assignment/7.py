
with open("notes.txt","r") as file:
    l=file.read()
    print(len(l))
    word=l.split()
    print(word,len(word))


