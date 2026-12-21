def sort(l,n,i):
    if n == 1 :
        return l
    if i == n-1:
        return sort(l,n-1,0)
    if l[i]>l[i+1]:
        l[i],l[i+1]=l[i+1],l[i]
    return sort(l,n,i+1)
l=list(map(int,input().split(',')))
print(sort(l,len(l),0))
