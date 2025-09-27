n1 = int(input("Enter Starting point: "))
n2 = int(input("Enter Ending point: "))
for i in range(n1, n2+1):
    out = (i%3 == 0) * "Fizz" + (i%5 == 0) * "Buzz"
    print(out or i)