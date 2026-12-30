arr1=list(map(int,input("enter the first array: ").split(" ")))

arr2=list(map(int,input("enter the second array: ").split(" ")))
arr1.extend(arr2)
arr1.sort()
print(arr1)