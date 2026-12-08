##student=[85,78,90,88,97,99]
##print(max(student))
##print(min(student))
##
##fruit=["apple","oramge","mamgo","banana"]
##for i in range(len(fruit)):
##    print(i+1,fruit[i])
##

n=int(input())
m=[]
for i in range(n):
    mark=int(input())
    m.append(mark)
print(m)
h=int(input("enter remove valve"))
k=int(input("enter insert valve"))
for i in range(len(m)):
    if m[i]==h:
        m.pop(i)
        m.insert(i,k)
print(m)
g=0
for i in range(len(m)):
    g+=m[i]
print(g)
print("average",g/len(m))
u= m[0]
for i in range(len(m)):
    if m[i] > u:
        u = m[i]
print(u)
print(min(m))
d=0
v=0
for i in range(len(m)):
    if m[i]%2==0:
        d+=1
    else:
        v+=1
print(d)
print(v)
        
        

               
