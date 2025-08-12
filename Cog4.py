c=int(input("Enter the no of students placed in CSE:"))
e=int(input("Enter the no of students placed in ECE:"))
m=int(input("Enter the no of students placed in MECH:"))
if(c<0 or e<0 or m<0):
    print("Input is Invalid")
elif(c==0 and e==0 and m==0):
    print("None of the department has got the highest placement")
else:
    print("Highest placement:")
    if (c>e and c>m):
        print("CSE")
    elif(e>c and e>m):
        print("ECE")
    elif(m>c and m>e):
        print("MECH")
    elif(c==e and c>m):
        print("CSE")
        print("ECE")
    elif(c==m and c>e):
        print("CSE")
        print("MECH")
    elif(e==m and e>c):
        print("ECE")
        print("MECH")
    else:
        print("CSE")
        print("ECE")
        print("MECH")
        
