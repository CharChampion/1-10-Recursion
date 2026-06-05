# Use recursion to print 1-10.

def rec(n):
    if n == 0:
        return 0
    print(n)
    rec(n - 1)
    
        

rec(10)