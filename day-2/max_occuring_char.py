s=input("enter a sentence : ")
d={}
for i in s:
    if i == " ":
        continue
    d[i]=1+d.get(i,0)
max_val=max(d.values())
max_key=[k for k,v in d.items() if v==max_val]
print("maximum occuring character is : ",*max_key,"with frequency of : ",max_val)
