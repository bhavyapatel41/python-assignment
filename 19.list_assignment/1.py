# 1
a=[10,20,30,40,50]
print(a[0],a[-1])

# 2
a=["b","a","d","s"]
a[1]="bhavya"
print(a)

# 3
a=[10,20,30,40,50]
for i in a:
    print(i)

# 4
a=[10,20,30]
a.append(40)
print(a)
a.insert(1,15)
print(a)
a.extend([50,60])
print(a)

# 5
a=[10,20,30,40,50]
a.remove(20)
print(a)
a.pop()
print(a)

# 6
a=[10,20,30,40]
print(20 in a)

# 7
a=[10,20,30,40,50]
print(len(a))

# 8
a=[1,2,3,4,5,6,7,8,9,10]
print(a[:5])

# 9
a=[10,20,30,40,50,60]
print(a[::2])

# 10
a=[10,20,30,40,50]
b=a[::-1]
print(b)
print(a)

# 11
a=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
    ]
print(a[1][1])

# 12
a=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
    ]
for i in range(3):
    for j in range(3):
        print(a[i][j],end=" ")
    print()

# 13
a=[
    [1,2]
    ,[3,4]
    ]
s=0
for i in range(2):
    for j in range(2):
        s+=a[i][j]
print(s)

# 14
a=[
    [1,2],
   [3,4]
   ]
b=[
    [5,6],
    [7,8]
    ]
c=[
    [0,0],
    [0,0]
    ]


for i in range(2):
    for j in range(2):
        c[i][j]=a[i][j]+b[i][j]
print(c)

