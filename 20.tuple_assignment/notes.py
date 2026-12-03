#1
t=(1,2,3,4,5,6,7,8,9,10)
print(t,type(t))

#2
a=("bhavya",19,"vadodara")
print(a[0],a[1],a[2])

#3
print(t[0],t[2],t[len(t)-1])

#4
print(t[2:7])

#5
print(t[::-1])

#6
join=t+(10,20,30)
print(join)

#7
join=t*3
print(join)

#8
print(t.index(5))

#9
print(t.count(4))

#10
print(min(t),max(t),sum(t))

#11
for i in t:
    print(i,end=" ")

#12
tuple=10
print(type(tuple))#<class 'int'>

a=10,
print(type(a))#<class 'tuple'>

# #13
# t[2]=34
# print(t)#TypeError: 'tuple' object does not support item assignment

#14

person=("bhavya",19,[100,99,98])
name, age, marks = person
print(name,age,marks)

#15
a=1
b=2
a,b=b,a
print(a,b)  
