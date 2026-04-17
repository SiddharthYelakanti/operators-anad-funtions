# Three cyclists are riding at the speed of 10,20,30 km/h. find the average and compare which cyclist is riding slower than the average speed?

a = int(input("Enter the value 1: "))
b = int(input("Enter the value 2: "))
c = int(input("Enter the value 3: "))   

avg = (a + b + c) / 3
print("The average speed is:  ", avg)

if a < avg :
    print("The cyclist with speed ", a, "is slower than the average speed")
elif b < avg:
    print("The cyclist with speed ", b, "is slower than the average speed")
elif c < avg:
    print("The cyclist with speed ", c, "is slower than the average speed")
elif a < avg and b < avg:
    print(" Both a and b are slower than the average speed")
elif  a < avg and c < avg:
    print(" Both a and c are slower than the average speed")
elif b < avg and c < avg:
    print(" Both b and c are slower than the average speed") 
else:
    print("All cyclists are riding at the average speed or faster")   


