def fun1(n):
    for i in range(n):
        return i 
    
def fun2(n):
    for i in range(n):
        yield i

fun1(10)
fun2(10)