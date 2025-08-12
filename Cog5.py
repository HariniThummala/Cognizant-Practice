nt=int(input())
ref=input()
coup=input()
cir=input()
r=50
cost=0
if nt<5 or nt>40:
    print("Minimum of 5 and Maximum of 40 Tickets")
if cir not in 'kr':
    print("Invalid Input")
else:
    if cir=='k':
        cost=nt*75
        if nt>20:
            cost=cost-(cost*0.1)
        if coup=='y':
            cost=cost-(cost*0.02)
        if ref=='y':
            cost=cost+(nt*50)
        print("Ticket cost:{}".format(round(cost,2)))
    else:
        cost=nt*150
        if nt>20:
            cost=cost-(cost*0.1)
        if coup=='y':
            cost=cost-(cost*0.02)
        if ref=='y':
            cost=cost+(nt*50)
        print("Ticket cost:{}".format(round(cost,2)))
    
