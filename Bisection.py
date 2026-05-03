def eq(n):
    return n**3-n-11
    
a1=int(input("Enter 1st point : "))
a2=int(input("Enter 2nd point : "))

for i in range(10):
    mid=(a1+a2)/2
    result=eq(mid)
    if result > 0:
        a2=mid
    elif result<0:
        a1=mid
    else:
        break

print("a1:",a1,"\na2:",a2,"\nresult:",mid)
