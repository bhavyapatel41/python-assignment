
#2

s=input("Enter string : ")

alpha="abcdefghijklmnopqrstuvwxyz"
total=0
for i in s:
    for j in range(26):
        
        if i==alpha[j]:
            total+=j+1
            break

print(total)

#1
s=input("Enter string : ")
l=len(s)
count=0
for i in range(len(s)):
    #print(s[i])
    if s[i]=="w":
        if s[i+1]=="i":
            if s[i+2]=="s":
                if s[i+3]=="h":
                    count+=1


test=2
while(test>0):
    l=int(input("Enter length : "))
    s=input("Enter string : ")
    
    countw=0
    counti=0
    counts=0
    counth=0
    
    for i in range(len(s)):
        #print(s[i])
        if s[i]=="w":
            countw+=1
        if s[i]=="i":
            counti+=1
        if s[i]=="s":
            counts+=1
        if s[i]=="h":
            counth+=1

        r=min(counti,counth,counts,countw)
    
    
    print(r)

    test-=1
   

# print(count)

#3

s=input("Enter string : ")
count=0
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        sub=s[i:j]
        #print(s[i:j])
       # print(sub[0])
        if sub[0]==sub[len(sub)-1]:
            count+=1

print(count)

# #4

s=input("Enter string : ")
count=0
prime=True
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        sub=s[i:j]
        l=len(sub)
        for k in range(2,l):
            if l%k!=0:
                prime=False
    if prime:
        count+=1

print(count)

#5

l=3

# list=[]
# for i in range(l):
#     a=input()
#     list.append(a)

# print(list)


for i in range(l):
    a=input()
    if a=="India":
        print(i+1)

