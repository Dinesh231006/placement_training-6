arr=list(map(int,input("enter the array of integers: ").split()))
odd=[]
even=[]
for i in arr:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print("odd numbers are: ",*odd)
print("even numbers are: ",*even)