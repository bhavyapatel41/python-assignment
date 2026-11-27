#1
count=1
def even_sum(n,count):
    if n<10:
        return n
    if count%2==0:  
        return n%10+even_sum(n//10,count+1)
    else:
        return even_sum(n//10,count+1)


print(even_sum(583246,count))  

#2

def reverse(n):
    if n<10:
        print(n)
        return
    
    print(n%10,end="")

    reverse(n//10)   

reverse(4392)

#3

def palindrome(text):
    pass


# s="l3vel"
# if s[::-1]==s[::]:
#     print("p")
# else:
#     print("non")

#4

def char(text,ch):
    if text=="":
        return 0
    
    return char(text[1:],ch)

print(char("programming","m"))


