array=list(map(int,input("Enter the array elements separated by space: ").split()))
array.sort()
print("The second largest element in the array is:",array[-2])
print("The second smallest element in the array is:",array[1])