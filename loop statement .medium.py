# ATM 
"""
n=int(input())
vr=0
ivr=0
amount=0
for _ in range(n):
    num=int(input())
    if num%100==0 and num>0:
        vr+=1
        amount+=num 
    else:
        ivr+=1
print("vr",vr)
print("ivr",ivr)
print("amount",amount)

"""
# DIGITAL ROOT WITHOUT FORMULA 
"""
n=int(input())
while n>10:
    s=0
    while n>0:
        digit=n%10
        n=n//10
    n=s
print(s)
    
"""        
# PARKING FEE
"""
a=int(input())
b=int(input())
total=0
count=0
for _ in range(a):
    fee=int(input())
    if b<fee:
        count+=1
        total+=fee
    else:
        total+=fee
print(total,count)
"""
# power comsuption
n=int(input())
low=0
normal=0
high=0
for _ in range(n):
    num =int(input())
    if num<100:
        low+=1
    elif num>=100 and num<=300:
        normal+=1
    else:
        high+=1
print("low",low)
print("normal",normal)
print("high",high)






















