# #Beginner

# #1
# def welcome():
#     print("Welcome to Python")

# welcome()
# welcome()
# welcome()

# #2
# def greet(name):
#     print("Hello",name)

# greet("Bhavya")


# #3
# def show_number(number):
#     print(number)

# show_number(10)



# #4
# def add(a,b):
#     return a+b

# print(add(5,3))

# #5
# def square(number):
#     return number*number

# print(square(4))

# #6
# def is_even(number):
#     if number%2==0:
#         return True
#     else:
#         return False

# print(is_even(6))
# print(is_even(7))



# #7
# def get_full_name(first_name,last_name):
#     return first_name+" "+last_name

# print(get_full_name("Bhavya","Patel"))


# #8
# def introduce(name,city="Pune"):
#     print("My name is",name)
#     print("I live in",city)

# introduce("Bhavya")
# introduce("Bhavya","Ahmedabad")


# #9
# def sub(a,b):
#     return a-b

# print(sub(10,5))
# print(sub(5,10))


# #10
# def get_min_max(a,b):
#     if a<b:
#         return a,b
#     else:
#         return b,a

# print(get_min_max(10,5))
# print(get_min_max(3,8))



# #Intermediate Level

# #11
# def cal(a,b):
#     return a+b,a-b,a*b,a/b

# print(cal(10,5))

# #12
# def count_d(number):
#     count=0
#     if number==0:
#         return 1
#     while number>0:
#         count+=1
#         number=number//10
#     return count

# print(count_d(12345))
# print(count_d(0))

# #13
# def classify_number(number):
#     if number>0:
#         return "Positive"
#     elif number<0:
#         return "Negative"
#     else:
#         return "Zero"

# print(classify_number(10))
# print(classify_number(-5))
# print(classify_number(0))

# #14
# def calculate_total(price,quantity=1):
#     return price*quantity

# print(calculate_total(100))
# print(calculate_total(100,3))

# #15
# def create_email(username,domain="example.com"):
#     return username+"@"+domain

# print(create_email("bhavya"))
# print(create_email("bhavya","gmail.com"))

# #16
# def format_name(first,last,uppercase=False):
#     name=first+" "+last
#     if uppercase:
#         return name.upper()
#     else:
#         return name

# print(format_name("Bhavya","Patel"))
# print(format_name("Bhavya","Patel",True))

# #17
# def percentage(marks,total=100):
#     return (marks/total)*100

# print(percentage(85))
# print(percentage(450,500))

# #18
# def convert_minutes(minutes,seconds_per_minute=60):
#     return minutes*seconds_per_minute

# print(convert_minutes(5))
# print(convert_minutes(10,60))

# #19
# def student_details(name,age,city):
#     print("Name:",name)
#     print("Age:",age)
#     print("City:",city)

# student_details(city="Ahmedabad",name="Bhavya",age=18)

# #20
# def bill(item,quantity=1,price=100):
#     return quantity*price

# print(bill("Pen"))
# print(bill("Book",3,50))
# print(bill("Bag",price=500,quantity=2))


#Challenging

#22
def calculate_stats(a, b, c):
    if a>b and a>c:
        largest=a
    elif b>a and b>c:
        largest=b
    else:
        largest=c

    sum=a+b+c
    return sum,largest

print(calculate_stats(1,2,3))

    
#23
def make_sentence(subject, verb, object):
    return subject,verb,object

print(make_sentence(object="dandiya-rash",subject="I",verb="like"))

#24
def apply_discount(price, discount=0):
    return price-(price*discount/100)

print(apply_discount(1000,50))

#25
def calculate_pay(hours,rate=200,bonus=0):
    return hours * rate + bonus

print(calculate_pay(2,bonus=400))

#26
def get_coordinates(x=0, y=0):
    return x,y

print(get_coordinates())
print(get_coordinates(y=5))

#27
def compare(a, b):
    if a>b:
        greater="A is greater"
        diff=a-b
    elif b>a:
        greater="B is greater"
        diff=b-a
    else:
        greater="equal"
        diff=0
        
    return greater,diff

print(compare(3,4))


#28
def convert_temperature(value, scale="C"):
    if scale=="C":
        return (value*9/5)+32
    else:
        return (value-32)*5/9

print(convert_temperature(100))
print(convert_temperature(212, "F")) 

#29

def calculate_result(marks, passing_marks=35):
    if marks>=passing_marks:
        return "pass"
    else:
        return "fail"

print(calculate_result(45))
print(calculate_result(23))

def order_summary(item, quantity=1, price=100, delivery_fee=40):
    total_cost=(quantity*price)+delivery_fee
    return total_cost

print(order_summary("pen",delivery_fee=50))


