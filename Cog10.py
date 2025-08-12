n=int(input("Enter the car no:"))
s=str(n)
if len(s)<4 or len(s)>=5:
    print("{} is not a valid car number".format(n))
else:
    sm=0
    while(n!=0):
        d=n%10
        sm=sm+d
        n=n//10
    if sm%3==0 or sm%5==0 or sm%7==0:
        print("Lucky Number")
    else:
        print("Sorry its not my lucky number")
