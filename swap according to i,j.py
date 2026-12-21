def f(l,i,j):
    if i>=j:
        return
    f(l,i+1,j-1)
    l[i],l[j]=l[j],l[i]
    
    return
l=[2,3,4,68,9]
i=0
j=len(l)-1
f(l,i,j)
print(l)
