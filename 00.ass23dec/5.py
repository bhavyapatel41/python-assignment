# num=(1,3,4)
# num=num+(30,)
# print(num)


# a,b,c,d=num

# numbers=(1,2,3,4,4)

# a,*b,c=numbers
# print(a,b,c)

# print(numbers[:3])

#34
t=tuple((input().split()))
t1="8"

c=t.count(t1)
print(c)

#35

if t1 in t:
    print(t.index(t1))
else:
    print("index=-1")

#36



s=t[0]
count=0
for i in t:
    if i>s:
        s=i
        count+=1

print(s,count)

for i in range(3):
    if i == 1:
        continue
else:
    print("Done")