# def countdown(n):
#     if n==0:
#         print("Done")
#         return
#     print(n)
#     return countdown(n-1)

# countdown(3)

# def countup(n):
#     if n==0:
#         print("Done")
#         return
    
#     countup(n-1)
#     print(n)


# countup(6)

count=4
def countup(n):
    if n>count:
        print("Done")
        return
    print(n)
    return countup(n+1)


countup(1)

#or

count=0
def countup(n,count):
    if n==count:
        print("Done")
        return
    count+=1
    print(count)
    countup(n,count)

countup(4,count)
