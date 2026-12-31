# # set1={1,2,3,4,5}
# # set2={11,22,33,44,55}
# # set3=set()

# # for i in set1:
# #     for j in set2:
# #         if len(set3) < 5:
# #             set3.add(i*j)
# #         # set3.add(i*j)



# # print(set3)

# # lst=[44,43,5,3,1,5]
# # target=46
# # for i in range(len(lst)):
# #     for j in range(len(lst)):
# #         a=lst[i]+lst[j]
# #         if a==46:
# #             print("sum is : ",a,lst[i],lst[j])

# # #with 2 pointer
# # lst.sort()
# # i=0
# # j=len(lst)-1
# # while(i<j):
# #     a=lst[i]+lst[j]
# #     if a==target:
# #         print(lst[i],lst[j])
# #         break
# #     elif a>target:
# #         j-=1
# #     else:
# #         i+=1
        

# #17
# s = set(input("Enter values: ").split())

# print(s)

# #18
# print("cities",len(s))

# #19
# a=9
# for i in s:
#     i=int(i)
    
#     if i==a:
#         print("booked")
#         break

# #20

# list1 = input("Enter barcode numbers: ").split()

# s1=set()
# count=0

# for i in list1:
#     if i in s1:
#         count+=1
#     else:
#         s1.add(i)

# print("repeat scans : ",count)


# #21
# s1=set(input("Enter set 1 : ").split())
# s2=set(input("Enter set 2 : ").split())
# count=0

# for i in s1:
#     if i in s2:
#         count+=1

# print(count)

# #22
# countd=0

# s=s1|s2

# for i in s:
#     countd+=1
# print(countd)

#23

s3=set(input("Enter set : ").split())

print(len(s3))

#24
id=705
for i in s3:
    i=int(i)
    if i!=id:
        print("pending")
        break
    # else:
    #     print("pending")

