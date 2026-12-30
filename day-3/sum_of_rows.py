m=int(input("Enter the number of rows: "))
n=int(input("enter the number of columns:"))
matrix=[]
for i in range(m):
    row=input(f"Enter the elements of row {i+1} separated by space: ").split()
    row=list(map(int,row))
    matrix.append(row)
row_sums=[] 
for i in range(m):
    row_sums.append(sum(matrix[i]))
print("The sum of each row is:",row_sums)