
# # #1
# # list=eval(input("Enter list : "))
# # print(list)
# # print("first : ",list[0],"last : ",list[len(list)-1])

# #2

# color=eval(input("Enter list : "))

# # color=["red","blue","green","yellow"]
# print(color[2])

# #3

# food=eval(input("Enter list : "))

# print(food[-2])

# #4
# s=eval(input("Enter list : "))
# position=int(input("Enter index posi : "))
# new_score=int(input("Enter new score : "))
# s[position]=new_score
# print(s)

# #5
# list=eval(input("Enter list : "))

# print(list[:3])

# #6
# print(list[2:])

# #7
# print(list[::-2])

# #8
# print(list[::-1])

# #9
# list.append(20)
# print(list)

# #10
# list.extend([30,20,230])
# print(list)

# #11
# numbers=eval(input("Enter list : "))
# target=int(input("Enter target : "))

# print(numbers.count(target))

# #12
# numbers=eval(input("Enter list : "))
# numbers.sort()
# print(numbers)

#13
m=[
    [11,12,13],
    [21,22,23]
]
print(m[0][1])

#14

total1=0
total2=0

for i in range(len(m[0])):
    total1+=m[0][i]

for i in range(len(m[0])):
    total2+=m[1][i]

print(total1,total2)

#15
a=[
    [1, 2],
    [3, 4]
]

b=[
    [5, 6],
    [7, 8]
]

c=[
    [0, 0],
    [0, 0]
]

for i in range(2):
    for j in range(2):
        c[i][j] = a[i][j] + b[i][j]

print(c)
# for i in range(2):
#     for j in range(2):
#         print(c[i][j], end=" ")
#     print()   