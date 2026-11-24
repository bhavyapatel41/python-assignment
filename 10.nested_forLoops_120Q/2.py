s1=input("Enter string 1 : ")
string=""
for i in range(len(s1)):
    count=0
    for j in range(len(s1)):
            if s1[i]  not in string:
                count+=1
                string+=s1[i]
            else:
                continue    
   
    print(s1[i],count)




