#49
# num=int(input("Enter num : "))

# for i in range(1,num):
#     if num%i==0:
#         pass
#         # print(f"{i}->{num}",end=" ")
#     # print()

#50----half
num=int(input("Enter num : "))
sum=0

for j in range(num):
    for i in range(1,j):
        if num%i==0:
            sum+=i

if sum==num:
    print("perfect square")
else:
    print("not perfect")

