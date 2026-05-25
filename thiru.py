#remove zeros
n=list(map(int,input().split()))
for i in n:
    if i==0:
        n.remove(i)
print(n)
