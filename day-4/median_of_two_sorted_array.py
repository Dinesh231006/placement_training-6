arr1=list(map(int,input("Enter the first sorted array elements separated by space: ").split()))
arr2=list(map(int,input("Enter the second sorted array elements separated by space: ").split()))
merged_array=arr1+arr2
merged_array.sort()
n=len(merged_array)
if n%2==1:
    print("The median of the two sorted arrays is:",float(merged_array[n//2]))
else:
    print("The median of the two sorted arrays is:",(merged_array[n//2-1]+merged_array[n//2])/2)