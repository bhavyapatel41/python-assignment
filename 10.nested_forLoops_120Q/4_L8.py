#64,65 left------

#57
n=int(input("ENter n : "))
for i in range(1,n+1):
    for j in range(i):
        print("*",end="")
    print()

#58
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end="")
    print()

#59
for i in range(1,n+1):
    for j in range(1,i+1):
        print(i,end="")
    print()

#60

for i in range(n,0,-1):
    for j in range(i):
        print("*",end="")
    print()

#61

for i in range(n+1):
    for j in range(n-i):
        print(" ",end="")
    for j in range(i):
        print("*",end="")
    print()

#62

for i in range(n+1):
    for j in range(n-i):
        print(" ",end="")
    for j in range(1,i*2):
        print(j,end="")
    print()


#63
for i in range(n+1):
    for j in range(n-i):
        print(" ",end="")
    for j in range(1,i*2):
        print(i,end="")
    print()

#65--left

# n1=7

# for i in range(n1+1):
#     for j in range(n1-1,-1,-2):
#         print(" ",end="")
#     for j in range(1,i*2):
#         print("*",end="")

#     print()

#66
r=4
c=5
for i in range(1,r+1):
    for j in range(1,c+1):
        if i==1 or i==r:
            print("*",end="")
        elif j==1 or j==c:
            print("*",end="")

        else:
            print(" ",end="")
    print()

# #67

# for i in range(n+1):
#     for j in range(i+1):
#         if j==0 or i==n or i==j:
#             print("*",end="")
      
        
#     print()



# for i in range(n+1):
#     for j in range(i+1):
#         # if j==0 or i==n or i==j:
#         print(f"{i},{j}",end="")
      
        
#     print()

#68
for i in range(1,6):
    for j in range(1,6):
        print(f"{i},{j}",end=" ")
        # if i==1 or i==5 or j==1 or j==5:
        #     print("1",end="")
        # else:
        #     print("0",end="")
    print()

#69
for i in range(1,6):
    for j in range(1,6):
        if i==j or i+j==6:
            print("*",end="")
        else:
            print(" ",end="")

        
    print()



