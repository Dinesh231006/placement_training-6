matrix=[[1,2,3],
        [4,5,6],
        [7,8,9],
        [10,11,12]]
ans=[]
for i in range(2):
    for j in range(len(matrix)):
        ans.append(max(matrix[j]))
    if i == 1:
        print("The second largest element in the matrix is:",max(ans))
        break
    for row in matrix:
        if max(ans) in row:
            row.remove(max(ans))
            break
    ans=[]
