

# # n=int(input("Enter entries : "))
# # d={}

# # for i in range(n):
# #     key=input("Enter keys : ")
# #     value=input("Enter value : ")
# #     d[key]=value

# # print(d)


# #25

# names=input("Enter name : ").split()
# marks=input("Enter marks : ").split()

# sname="Neha"
# d={}
# for i in range(len(names)):
#     d[names[i]]=int(marks[i])
#     if names[i]==sname:
#         print(marks[i])


# # #27
# # n="pencil"
# # qt=6
# # for i in range(len(names)):
# #     marks[i]=int(marks[i])
# #     if names[i]==n:
# #         marks[i]=marks[i]+6
# #         print(f"{names[i]}={marks[i]}")

# #28
# topper=0
# name=""
# for i in range(len(names)):
#     marks[i]=int(marks[i])
#     if topper<marks[i]:
#         topper=marks[i]
#         name=names[i]
# print(topper,name)

#29

words=input().split()
d1={}

for i in words:
    print(i)
    if i in d1:
        d1[i]+=1
    else:
        d1[i]=1

for key,value in d1.items():
    print(key,value)

#30

name="Ravi"

print("votes = ",d1.get(name,0))


