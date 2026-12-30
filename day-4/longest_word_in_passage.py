s=input("enter the passage: ").split()
d={}
for i in s:
    d[i]=len(i)
print("The longest word in the passage is:",max(d, key=d.get))