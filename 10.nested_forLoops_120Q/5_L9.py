# #70

# word=input("ENter word : ")
# n=int(input("Enter num : "))

# for i in word:
#     for j in range(1,n+1):
#         print(f"{i}{j}",end=" ")
#     print()

# #71---left

# word=input("ENter word : ")
# l=len(word)
# for i in range(len(word)):
#     for j in range(i,len(word)):
#         # if word[i]-word[j]>5:
#             print(word[i],word[j],end="")
#     print()


#75
n=int(input("Enter N: "))

for i in range(1,n+1):
    for j in range(1,11):
        print(i,"x",j,"=",i*j)
    print()


#76
rows=int(input("Enter rows: "))
columns=int(input("Enter columns: "))

for i in range(rows):
    for j in range(1,columns+1):
        print(chr(65+i)+str(j),end=" ")
    print()


#77
rows=int(input("Enter rows: "))
seats=int(input("Enter seats: "))

for i in range(rows):
    for j in range(1,seats+1):
        if j%2==1:
            print(100,end=" ")
        else:
            print(150,end=" ")
    print()

#78   
n=int(input("Enter students: "))
max_p=0
student=0

for i in range(1,n+1):
    s=input("Enter attendance: ")
    p=0
    a=0

    for j in s:
        if j=="P":
            p+=1
        elif j=="A":
            a+=1

    print(f"Student{i}P = {p},A = {a}")

    if p>max_p:
        max_p=p
        student=i

print(f"Student{student}has highest attendance.")