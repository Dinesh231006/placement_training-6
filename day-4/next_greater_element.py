array=(list(map(int,input("Enter the array elements separated by space: ").split())))
n=int(input("Enter the value of n: "))
array.append(n)
array.sort()
array=list(set(array))
if n== array[-1]:
    print("No next greater element found")
else:
    
    print("The next greater element is:", array[array.index(n)+1])