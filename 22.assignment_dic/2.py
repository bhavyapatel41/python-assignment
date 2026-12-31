#1 and 2
student={
    "name":"bhavya",
    "roll_no":3,
    "course":"cse"

}

for i in student.values():
    print(i)

for i in student:
    print(i)

for i in student.items():
    print(i)

#3
book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}

print(book.get("title"))
print(book.get("price"))
print(book.get("publisher", "Not Available"))

#4

student2={
    "name":"bhavya",
    "roll_no":3,
    "course":"cse"

}

print(student2)
student2.clear()
print(student2)

#5

s={
    "m1":33,
    "m2":45,
    "m3":99,
    "m4":98
}

total=0
count=0
highest=0

for i in s.values():
    count+=1
    total+=i
    avg=total/count
    if (i>highest):
        highest=i

    l=min(s.values())

print(total,avg,highest,l)

#6
products={
    "pen":50,
    "pencil":34,
    "laptop":500000

}

name=input("enter product name : ")

for i in products.keys():
    if name==i:
        print(products.get(i))
        break
    else:
        print("product not found")
        break

#7
fruits = {"Apple": 120, "Banana": 50, "Mango": 90}

name=input("enter product name : ")
if name in fruits.keys():
    print("Fruit exists")
else:
    print("Fruit does not exist")

price = int(input("Enter price: "))

if price in fruits.values():
    print("Price exists")
else:
    print("Price does not exist")

#8
e={
    "bhavya":500000,
    "kashvi":400034,
    "vaishvi":344

}
count=0
for i in e.items():
    #print(i[0],i[1])
    if i[1]>40000:
        print(i[1])
        count+=1

print(count)

# #9
numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}

for i in numbers.items():
    if(i[1]%2==0):
        print("even ",i[0])
    else:
        print("odd ",i[0])

# #10
price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}

for key in price:
    p=price[key]
    q=quantity_sold[key]
    print("revenue",key,p*q)



# #11 and 12 

students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}

highest=0
lowest=100

for name,dic in students.items():
    print(name)
    total=0
    for sub,marks in dic.items():
        print(sub , marks)
        total+=int(marks)
        
    per=float(total/3)
    if per>highest:
        highest=per
    if per < lowest:
        lowest = per
    print("total",total)
    print("per",per)

print(highest,lowest)

# #13
quantity={"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 2}
total=0
for key,value in quantity.items():
    #print(key,value)
    if(value<10):
        print(key)
    total+=value

print(total)

# #14

contacts = {
    "Aisha": "9876543210",
    "Rahul": "9876543211",
    "Meena": "9876543212"
}

while(True):
    
    print("\n\n1.search contact")
    print("2.names")
    print("3.all contact")
    print("4.clear")
    print("5.exit")
    a=int(input("Enter ..."))
    match a:
        case 1:
            name=input("Enter name for contact search : ")
            print(contacts.get(name,"not founded"))
        case 2:
            for key in contacts.keys():
                print(key)
        case 3:
            for key,value in contacts.items():
                print(key,value)
        case 4:
                contacts.clear()
                print("cleared everthing")
        case 5:
            print("Exit")
            break

#15

menu={
    "pizza":100,
    "pasta":200,
    "meggie":50
}

order={}

print(type(order))

dishes=input("Enter dish : ")
qt=int(input("Enter qqt : "))
total=0

price=menu.get(dishes,"not")

if price=="not":
    print("dish not ava")
else:
    order[dishes]=qt
    print(order)
    for dname,qt in order.items():
        price=menu.get(dname)
        a=price*qt
        print(dname,qt,price,a)
        total+=a
print(total)
order.clear()
print("Order after clear:", order)