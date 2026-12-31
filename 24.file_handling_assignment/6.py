
with open("notes.txt","r") as file:
    l=file.readlines()
    print(len(l))
    word=l.split()
    print(word,len(word))


