# #Level 1 — Nested Loop Basics
#26,34------------------------------------------------left
# #1
# for i in range(1,4):
#     for j in range(1,4):
#         print(i,j)

# #2
# N=int(input("Enter num : "))

# for i in range(1,N+1):
#     for j in range(1,N+1):
#         print(f"{i}*{j}={i*j}")

# #3
# ch=input("ENter character : ")
# row=int(input("Enter row : "))
# col=int(input("Enter col : "))
# for i in range(row):
#     for j in range(col):
#         print(ch,end="")
#     print()

# #4
# row=int(input("Enter row : "))
# col=int(input("Enter col : "))
# for i in range(row):
#     for j in range(col):
#         print(f"({i},{j})",end=" ")
#     print()

#5
# num=int(input("Enter num : "))

# for i in range(1,num+1):
#     for j in range(1,4):
#         print(i,end="")
#     print()

#6
# num=int(input("Enter num : "))
# for i in range(1,num+1):
#     for j in range(1,num+1):
#         print(j,end="")
#     print()

# #7
# num=int(input("Enter num : "))

# for i in range(1,num+1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

# #8
# num=int(input("Enter num : "))

# for i in range(num,0,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

# #9
# row=int(input("Enter row : "))
# col=int(input("Enter col : "))
# for i in range(row):
#     for j in range(col):
#         print("*",end="")
#     print()

# #10
# num=int(input("Enter num : "))

# for i in range(1,num+1):
#     for j in range(1,num+1):
#         if j%2==0:
#             print("1",end="")
#         else:
#             print("0",end="")
#     print()

# #11
# row=int(input("Enter row : "))
# col=int(input("Enter col : "))

# for i in range(1,row+1):
#     for j in range(1,col+1):
#         if j%2==0:
#             print(j,end=" ")
#     print()

# #12
# num=int(input("Enter num : "))

# for i in range(1,num+1):
#     for j in range(1,num+1):
#         if j%2==1:
#             print(j,end=" ")
        
#     print()

# #13
# for i in range(4):
#     for j in range(4):
#         if (j+i)%2==0:
#             print("E",end=" ")
#         else:
#             print("O",end=" ")
#     print()

# #14
# num=int(input("Enter num : "))
# for i in range(num):
#     for j in range(num):
#         if i==j:
#             print("same",end=" ")
#         else:
#             print("different",end=" ")
#     print()

# #15

# num=int(input("Enter num : "))
# for i in range(num):
#     for j in range(num):
#         if i==j:
#             print("1",end=" ")
#         else:
#             print("0",end=" ")
#     print()

# #16

# for i in range(1,5):
#     for j in range(1,5):
#         if i%j==0:
#             print("X",end=" ")
#         else:
#             print("-",end=" ")
#     print()

# #17

# num=int(input("Enter num : "))
# for i in range(1,num+1):
#     for j in range(1,num+1):
#         if j%i==0:
#             print(j,end=" ")
        
#     print()

# #18
# num=int(input("Enter num : "))
# for i in range(1,num+1):
#     for j in range(1,num+1):
#         if (i+j)>num:
#             print(i,j)

# #19

# num=int(input("Enter num : "))

# for i in range(1,num+1):
#     for j in range(1,num+1):
#         if (i*j)%2==0:
#             print(i,j,i*j)

# #20
# num=int(input("Enter num : "))

# for i in range(1,num+1):
#     for j in range(1,num+1):
#         if i==j:
#             print("SPECIAL",end=" ")
#         elif i+j==num:
#             print("PAIR",end=" ")
#         else:
#             print("NORMAL",end=" ")
#     print()

# #21
# ch=(input("Enter char : "))

# for i in ch:
#     for j in range(len(ch)):
#         print(i,end="")
#     print()

# #22
# ch=(input("Enter char : "))

# for i in ch:
#     for j in range(0,len(ch)+1):
#         print(i,j)
    
#23

# ch=(input("Enter char : "))

# for i in ch:
#     for j in ch:
#         if  i==j:
#          print("same")
#         else:
#            print("different")

# #24

# s1=input("Enter string 1 : ")
# s2=input("Enter string 2 : ")

# for i in s1:
#     for j in s2:
#         if i==j:
#             print(i,j)

# #25

  
# s1=input("Enter string 1 : ")
# s2=input("Enter string 2 : ")
# count=0
# for i in s1:
#     for j in s2:
#         if i==j:
#             count+=1
# print("count of equal ch: ",count)    

#26------------------------------------------------left
# s1=input("Enter string 1 : ")
# for i in range(len(s1)):
#     count=0
#     for j in range(len(s1)):
#         if s1[i]==s1[j]:
#             count+=1
   
#     print(s1[i],count)
            
# #27
# s1=input("Enter string 1 : ")

# for i in s1:
#     if i in "AEIOUaeiou":
#         print(f"{i} = Vowel")
#     else:
#         print(f"{i} = consonant")

# #28

# s1=input("Enter string 1 : ")
# s2=input("Enter string 2 : ")
# common=""
# for i in s1:
#     for j in s2:
#         if i==j and i not in common:
#             common+=i

# print("Common characters:", common)

       
# #29
# s1=input("Enter string 1 : ")

# for i in s1:
#     for j in s1:
#         print(i,j)
     
#30
# s1=input("Enter string 1 : ")

# for i in s1:
#     for j in s1:
#         if i!=j:
#             print(i,j,end=" , ")

# #Level 4 — Strings + Conditions + ASCII

# #31

# s1=input("Enter string 1 : ")
# for i in s1:
#     for j in s1:
#         if i==j:
#             print("same")
            
#         else:
#             print("Diff")

#32
# s1=input("Enter string 1 : ")

# vowel=""
# con=""

# for i in s1:

#     if i in "AEIOUaeiou":
#         vowel=i
#     else:
#         con=i

#     print(vowel,con,end=" , ")

# s1 = input("Enter string: ")

# for i in s1:
#     if i in "AEIOUaeiou":
#         for j in s1:
#             if j not in "AEIOUaeiou":
#                 print(i,j,sep="-")

# #33

# s1 = input("Enter string: ")

# for i in s1:
#     for j in s1:
#         if i.isupper() and j.isupper():
#             print("u-u")
#         else:
#             print("l-l")

#34

#35

#Level 5 — split() + Nested Loops (SKIP)

# #36
# s1 = input("Enter string: ").split()
# print(s1)

# #37
# s1 = input("Enter string: ")
# word=s1.split()

# for i in range(len(word)):
#     for j in range(i+1,len(word)):
#         if len(word[i])==len(word[j]):
#             print(word[i],word[j])

# #38
# s1 = input("Enter string: ")
# word=s1.split()

# for i in range(len(word)):
#     print(word[i])


