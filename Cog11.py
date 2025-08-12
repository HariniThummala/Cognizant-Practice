n=int(input())
if n<=0 or n>=20:
    print("Invalid Range")
c=[]
for i in range(n):
    x=input()
    c.append(x)
s=input()
if s in c:
    print("{} course is available".format(s))
else:
    print("{} course is not available".format(s))
    
