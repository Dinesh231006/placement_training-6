arr=list(map(int,input("enter the array: ").split(" ")))
d={}
for i in arr:
    d[i]=d.get(i,0)+1   
res=[key for key,value in d.items() if value>1]
print(*res)