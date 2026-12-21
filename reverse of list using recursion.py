def fun(l):
    if len(l)==0:
        return
    x=l.pop(-1)
    fun(l)
    l.insert(0,x)
    return
l=[5,9,4,1,2]
fun(l)
print(l)
