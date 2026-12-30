arr=[0,5,4,0,2,6,7,4]
for i in range(len(arr)):
    if arr[i]==0:
        arr.append(arr.pop(i))
print(arr)