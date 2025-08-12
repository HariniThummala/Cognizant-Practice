'''n=int(input())
s=input()
sm=0
for i in range(1,n+1):
    sm=sm+(i*ord(s[i-1]))
print(sm)

o=1 2 3 4 5
l=1 1 3 3 4

n=int(input())
o=[i for i in range(1,n+1)]
l=list(map(int,input().split()))
c=0
for i in o:
    if i not in l:5
        c+=1
print(c)


n=int(input())
l=list(map(int,input().split()))
fh=l[:(n//2)]
lh=l[(n//2):]
print(fh,lh)
if sum(fh)<sum(lh):
    print(l[::-1])

n=int(input())
l=list(map(int,input().split()))
c=0
for i in range(n-2):
    if l[i]+l[i+2]==l[i+1]:
        c+=1    
print(c)

'''











































































