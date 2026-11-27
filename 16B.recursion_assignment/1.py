
#Section A

#1
def show(n):
    if n == 0:
        print("Stop")
        return

    print(n)
    show(n - 1)
    print(n)

show(2)

# output:
# 2
# 1
# stop 
# 1
# 2



#2
def total(n):
    if n == 0:
        return 0

    return n + total(n - 1)

#base case is whtn n==0 function stop beaz it return after it nothing is executed

#3
def count(n):
    if n == 0:
        return

    count(n - 1)

count(2)

# if   count(n + 1) then n will not be 0(base case) so recursiveerror will come 

# #4
# def answer(n):
#     if n == 0:
#         return 0

#     n + answer(n - 1)

# print(answer(3))

# #called as answer(3) return none becz retuen keyword is missing

#5
def countdown(n):
    if n==0:
        print("Done")
        return
    print(n)
    return countdown(n-1)

countdown(3)

#6

# def countup(n):
#     if n==0:
#         print("Done")
#         return
    
#     countup(n-1)
#     print(n)


# countup(6)


def countup(n):
    if n>=a:
        print("Done")
        return
    print(n)
    return countup(n+1)

a=4
countup(a)

#7

def sum_to(n):
    if n==0:
        return 0
    
    return n+sum_to(n-1)

print(sum_to(5))
print(sum_to(0))

#8
def factorial(n):
    if n==0:
        return 1

    return n*factorial(n-1)

print(factorial(3))

#9
def digit_sum(n):
    if n<10:
        return n

    return n%10+digit_sum(n//10)

print(digit_sum(583))  
print(digit_sum(7))    
print(digit_sum(0))    

#10

def power(base, exponent):
    if exponent==0:
        return 1


    return base*power(base,exponent-1)

print(power(2, 5))  # 32
print(power(9, 0))  # 1
print(power(3, 1))  # 3


#11

def count_digits(n):
    if n==0 or n<10:
        return 1

    return 1+count_digits(n//10)



print(count_digits(5382))  # 4
print(count_digits(6))     # 1
print(count_digits(0))     # 1

#12-----left

def reverse_text(text):

    if text=="":
        return ""

    return reverse_text(text[1:])+text[0]

print(reverse_text("cat"))  # "tac"
print(reverse_text("a"))    # "a"
print(reverse_text(""))     # ""

# a="dqw"
# print(a[::-1])

#14

def max_digit(n):
    if n==0:
        return 0
    
    last=n % 10
    remaining=max_digit(n // 10)

    if last>remaining:
        return last
    else:
        return remaining

print(max_digit(4729))
print(max_digit(555))
print(max_digit(0))



#13 and 15 

def mystery(n):
    if n <= 1:
        return n

    return mystery(n - 1) + mystery(n - 2)

print(mystery(4))
print(mystery(2))

#dry run in notebook


# #16
# #fix factorial
# def factorial(n):
#     if n == 0:
#         return 1

#     return n * factorial(n - 1)
# print(factorial(4))

# #17 fix code
# def stop_at_zero(n):
#     if n == 0:
#         return
    
#     print(n)
#     return stop_at_zero(n-1)
# stop_at_zero(4)

print(7//10)