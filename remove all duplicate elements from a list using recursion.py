def remove_duplicates(l,i,r):
    if i == len(l):
        return r
    if l[i] not in r:
        r.append(l[i])
    return remove_duplicates(l,i+1,r)
l=list(map(int,input().split()))
print(remove_duplicates(l,0,[]))
