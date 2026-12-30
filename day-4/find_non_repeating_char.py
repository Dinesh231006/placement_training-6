s=input("enter the passage: ").split()
d={}
for i in s: 
    d[i]=d.get(i,0)+1
res=[k for k,v in d.items() if v==1]
if len(res)==0:
    print("No non-repeating character found")
else:
    print("The non-repeating characters in the passage are:",*res)