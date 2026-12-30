matrix=[[1,2,3],
        [4,5,6],
        [7,8,9]]
for i in range(len(matrix)):
    if i%2!=0:
        a=matrix[i]
        print(*a[-1::-1],end=" ")
    else:
        a=matrix[i]
        print(*a,end=" ")