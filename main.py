num=int(input("enter a number: "))
sum=0
i=num
while i > 0:
    digit= i % 10
    sum+=digit**3
    i//=10
if num==sum:
    print("its an Armstrong number")
else:
    print("its not an Armstrong number")