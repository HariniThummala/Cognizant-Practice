spring=[3,4,5]
summer=[6,7,8]
autumn=[9,10,11]
winter=[12,1,2]
m=int(input("Enter the month:"))
if m<=0 or m>=13:
    print("Invalid month")
else:
    if m in spring:
        print("Spring")
    if m in summer:
        print("Summer")
    if m in autumn:
        print("Autumn")
    if m in winter:
        print("Winter")
    
