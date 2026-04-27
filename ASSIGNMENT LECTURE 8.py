"""def bisectionsearch(x):
    epsilon=0.01
    low=0
    high=x 
    ans=(high+low)/2
    while abs(ans**2-x)>=epsilon:
        if ans**2<x :
            low=ans
        else:
            high=ans
        ans = (high + low) / 2
    return ans
def count_nums_with_close_to(n,epsilon):
    count=0
    for i in range(n**3):
        sqrt=bisectionsearch(i)
        if abs(n-sqrt)<epsilon:
            count+=1
            print("i= ",i,"sqrt=", sqrt)
        if sqrt>n+epsilon:
            break
    return count
print( count_nums_with_close_to(10,0.1))"""

"""def even_1(x):
    return x%2==0
def apply(creteria,n):
    count=0
    for i in range(1,n+1):
        if creteria(i):
            count+=1
    return count
print(apply(even_1,10))"""

###################################
############# AT HOME #######################
###################################

def is_palindrome(s):
    """ s is a string
    Returns True if s is a palnidrome and False otherwise. 
    A palindrome is a string that contains the same 
    sequence of characters forward and backward """
    return s==s[::-1]

# For example:
#print(is_palindrome("222"))   # prints True
#print(is_palindrome("2222"))   # prints True
#print(is_palindrome("abc"))   # prints False


def f_yields_palindrome(n, f):
    """ n is a positive int
        f is a function that takes in an int and returns an int
    Returns True if applying f on n returns a number that is a
    palindrome and False otherwise.  """
    return is_palindrome(str(f(n)))


# For example:
def f(x):
    return x+1

def g(x):
    return x*2

def h(x):
    return x//2

print(f_yields_palindrome(2, f))   # prints True
print(f_yields_palindrome(76, f))   # prints True
print(f_yields_palindrome(11, g))   # prints True

   
