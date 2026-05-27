# print number from 1 to n
"""
n=int(input())
for i in range(1,n+1):
    print(i,end=" ")
"""

# print even number  upto n
"""
n=int(input())
for i in range (1,n+1):
    if i%2==0:
        print( i , end=" ")
"""        
# print sum of number
"""
n=int(input())
m=0
for i in range(1,n+1):
    m+=i
print(m,end="")
    
"""

# print multiplication table
"""
n=int(input())
for i in range(1,11):
    print(n,"*",i,"=",n*i)
"""

# factorial number
"""
n=int(input())
fact=1
for i in range(1,n+1):
    fact*=i
print(fact)
"""
# count digit in a number
"""
n=int(input())
s=0
while n>0:
    digit= n%10
    s+=1
    n=n//10
print(s)
"""
# reverse
"""
n=int(input())
rev=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10
print(rev)

"""
#sum of digit
"""
n=int(input())
m=0
while n>0:
    digit=n%10
    m+=digit
    n=n//10
print(m)
"""
# print square
"""
n=int(input())
for i in range(1,n+1):
    print(i**2 , end=" ")
"""
#odd
"""
a,b=map(int,input().split())
for i in range(a,b+1):
    if i%2!=0:
        print(i,end=" ")


"""
# number divisor
"""
n=int(input())
for i in range(1,n+1):
    if n%i==0:
        print(i,end=" ")
"""
# primte number
"""
n=int(input())
m=0
for i in range(1,n+1):
    if n%i==0:
        m+=1
if m==2:
    print("prime")
else:
    print("not a prime")

"""

# star
"""
n=int(input())
for i in range(1,n+1):
    print("*",end="")
"""

# increasing number pattern
"""
n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
    """
#square
a,b=map(int,input().split())
print(a**b)












