s=input("Enter a string : ")
max=0
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        sub=s[i:j]#substring of s 
        if sub==sub[::-1]:
            length=len(sub)
            if(length>max):
                max=length

print(length)


