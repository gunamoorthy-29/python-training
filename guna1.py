##a = [101, 102, 103, 104, 105]
##n = int(input())
##flag = 0
for i in range(len(a)):
    if a[i] == n:
        flag = 1
        break
if flag == 1:
    print("found")
else:
    print("not found")
a = ['A', 'B', 'A', 'C', 'A', 'B']
d= 0
c=0
b=0
for i in range(len(a)):
    if a[i] == 'A':
        d+=1
    elif a[i] == 'B':
        c += 1
    else:
       b+=1
print("A votes:", d)
print("B votes:", c)
print("C votes:", b)

a = [4, 2, 4, 7, 4]
b=[]
for i in range(len(a)):
    if a[i] == 4:
       b.append([i])
print("the 4 found index are:",b)


a = ["Ravi", "Meena", "Karan"]

a.append("Asha")
a.insert(0, "Divya")

served = a.pop(0)
a.remove("Meena")

print("Served:", served)
print("Waiting:", a)
