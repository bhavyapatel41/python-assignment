
# # #1
# # person = dict(name="bhavya", age=19)
# # print(person)

# # #2
# # d = eval(input("Enter dictionary: "))
# # key = input("Enter key: ")

# # print(d[key])

# # #3
# # d = eval(input("Enter dictionary: "))

# # d["price"]=15
# # print(d)

# # #4
# # a = eval(input("Enter dictionary: "))
# # key = input("Enter key: ")

# # a[key]="Python"
# # print(a)

# # #5 -- pop(key) removes the named entry and returns its value.
# # b=eval(input("Enter dictionary: "))
# # key = input("Enter key: ")

# # r=b.pop(key)
# # print(b,r)

# # #6
# # c=eval(input("Enter dictionary: "))
# # for key in c:
# #     print(key, c[key])

# # #7----left
# # c=eval(input("Enter dictionary: "))
# # key=input("Enter key : ")
# # for key in c:
# #     print(c[key])
# # else:
# #     print("unknown")

# #8
# p=eval(input("Enter dictionary: "))
# total=0
# for key in p:
#     total+=p[key]
#     # print(p,key,p[key])

# print(total)

# #9
# p1=eval(input("Enter dictionary: "))
# p2=eval(input("Enter dictionary: "))
# p1.update(p2)
# print(p1)

# #10
# i=0

# dict={}

# while i<4:
#     word=input("Enter fruit : ").split()
    
#     for j in word:
#         print(j)
#         count=0
#         for k in word:
#             if j==k:
#                 count+=1

#         dict[j]=dict.get(j,0)+count
            

#     i+=1


# print(dict)

# #11

# p1=eval(input("Enter dictionary: "))
# h=0
# k=""
# for i in p1:
   
#     if p1[i]>h:
#         h=p1[i]
#         k=i
        

# print(k,h)

# #12

# dic={'Asha': {'Math': 90, 'Science': 85}, 
#      'Ravi': {'Math': 78, 'Science': 92}
#      }

# a="Ravi"
# b="Science"

# for i in dic:
#     c=dic[i]
    
#     for j in c:
#         if j==b and i==a:
#             print(c[j])
        # print(j,c[j])

#13
# p1=eval(input("Enter dictionary: "))
# new={}
# for i in p1:
#     new[p1[i]]=i
    
    
#     # print(i,p1[i])

# print(new)

# #14

# d1=eval(input("Enter dictionary: "))
# a=60
# for i in d1:
#     if d1[i]==a:
#         for j in d1:
#             if d1[i]<=d1[j]:
#                 print(j)

#15
d={'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
new={}
# for i in d:
#     c=d[i]
#     # print(i,d[i])
#     for j in c:
#         print(j,i)

#i=key and j=name
# for i in d:
#     c=d[i]
#     for j in c:
#         if j not in new:
#             new[j]=i
#         else:
#             new[j]=i+","+j


# print(new)

#---or---

for key,value in d.items():
    for name in value:
        if name not in new:
            new[name]=[]

        new[name].append(key)



for key,value in new.items():
    print(f"{key} : {",".join(value)}")

