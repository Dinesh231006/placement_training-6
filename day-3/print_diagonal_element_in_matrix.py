matrix=[[1,2,3],
        [4,5,6],
        [7,8,9]]
a=0
for i in matrix:
    print(" "*a,i[a],end='\n')
    a+=1
print()
for i in matrix:
    print(" "*a,i[a-1],end="\n")
    a-=1