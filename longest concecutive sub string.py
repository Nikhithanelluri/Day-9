s='abaccdeeefeeda'
k=3
i=0
j=0
mx=0
t={}
while j<len(s):
    t[s[j]]=t.get(s[j],0)+1
    while len(t)>k:
        t[s[i]]-=1
        if t[s[i]]==0:
            t.pop(s[i])
        i+=1
    mx=max(mx,j-i+1)
    j+=1
print(mx)
            
