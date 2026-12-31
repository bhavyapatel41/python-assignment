# #1

set1=set((input("Enter set : ")).split())
print(set1)

# #2
value=(input("Enter value : "))
if value in set1:
    print("true")
else:
    print("false")

#3
add_value=int(input("Enter value : "))

set1.add(add_value)
print(set1)

#4

if value in set1:
    set1.remove(value)

print(set1)

#5
set2=set((input("Enter set : ")).split())
print("number of unique values : ",len(set2))

#6
set3=set((input("Enter set : ")).split())
set4=set((input("Enter set : ")).split())

print("union : ",set3|set4,set3.union(set4))

#7
print("intersection : ",set3&set4,set3.intersection(set4))

#8
print(set3-set4)

#9
print(set3^set4)

#11
student_Id1=set((input("Enter set : ")).split())
student_Id2=set((input("Enter set : ")).split())

a=(student_Id1&student_Id2)
print(len(a))

#13
p1=set((input("Enter set : ")).split())
p2=set((input("Enter set : ")).split())

b=p1|p2
print(len(b))

#12
print(p1-p2)
print(p2-p1)

#14
print(p1-p2)

#15---left
s1=set((input("Enter set : ")).split())
s2=set((input("Enter set : ")).split())
s3=set((input("Enter set : ")).split())

a = (s1 & s2) | (s2 & s3) | (s1 & s3)

b = s1 & s2 & s3

print(a - b)
