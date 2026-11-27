#7. Practice Questions


#1
result = lambda n1,n2: n1 * n2

print(result(5,3))

#2
cube=lambda n:n*n*n
print(cube(4))

#3
check=lambda n:"positive" if n>0 else "negative"
print(check(3),check(-3))

#4
smaller=lambda a,b:a if a<b else b
print("samller",smaller(3,4))
print("samller",smaller(323,42))

#5
area_r = lambda n1,n2: n1 * n2

print(area_r(5,3))

#6
lowercase = lambda text: text.lower()

print(lowercase("python"))

#7
vowel=lambda ch: "vowel" if ch in "aeiou" else "not vowel"
print(vowel("f"))

#8

#-------assignment-------
#1
add=lambda a,b:a+b

print(add(10,20))

#2
square=lambda n:n*n

print(square(6))
#3
cube=lambda n:n*n*n

print(cube(3))

#4
check=lambda n:"Even" if n%2==0 else "Odd"

print(check(7))
#5
greater=lambda a,b:a if a>b else b
print(greater(45,32))

#6
temp=lambda c:(c*9/5)+32

print(temp(0))

#7
l=lambda text: len(text)

print(l("python"))

#8
uppercase = lambda text: text.upper()

print(uppercase("python"))

#9
last_ch=lambda text:text[len(text)-1]
print(last_ch("bhavya"))

#10
price=lambda o,d:o-(o*d/100)
print(price(1000,50))