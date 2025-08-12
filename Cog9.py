sal=int(input())
r=float(input())
if sal<=0 or r<1 or r>5:
    print("Invalid Input")
else:
    if r>=1 and r<=3:
        sal=sal+(sal*0.1)
    if r>=3.1 and r<=4:
        sal=sal+(sal*0.25)
    if r>=4.1 and r<=5:
        sal=sal+(sal*0.30)
print(int(sal))
