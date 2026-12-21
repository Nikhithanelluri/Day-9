def delete(l,i,n):
    if i == len(l):
        return l
    if i == n:
        l.pop()
        return l
    return delete(l,i+1,n)
l=list(map(int,input().split(',')))
n=int(input())
print(delete(l,0,n))
