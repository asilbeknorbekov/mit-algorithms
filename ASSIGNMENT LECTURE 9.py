"""def is_even(x):
    return x%2==0
print((lambda x: x%2==0)(9))"""

#TUPLE
"""
a=(1,2,3,4)
b=(5,6,7,8)
print("a=",a)
print("b=",b)
a,b=b,a
print("a=",a)
print("b=",b)"""

#TRY TO DO IT!
def char_counts(s):
    vowels=0
    cons=0
    for i in s:
        if i in "aeoiu":
            vowels+=1
        else:
            cons+=1
    return (vowels,cons)

#print(char_counts("abcd"))
#print(char_counts("zcght"))

def using(*s):
    return s
#print(using(1,2,3,4,5,6))
#############################################
################## AT HOME ####################
#############################################

# Trace this code:
# Figure out what it returns and then run it to check yourself.
def always_sunny(t1, t2):
    """ t1, t2 are non-empty """
    sun = ("sunny", "sun")
    first = t1[0] + t2[0]
    return (sun[0], first)

#print(always_sunny(('cloudy' ), ('cold',)))  # returns what? sunny,ccloud



def max_of_both(n, f1, f2):
    """ n is an int
        f1 and f2 are functions that take in an int and return a float
    Applies f1 and f2 on all numbers between 0 and n (inclusive). 
    Returns the maximum value of all these results.
    """
    maxval=f1(0)
    for i in range(n+1):
        if f1(i)>maxval:
            maxval=f1(i)
        if f2(i)>maxval:
            maxval=f2(i)
    return maxval
   
        

#print(max_of_both(2, lambda x:x-1, lambda x:x+1))  # prints 3
#print(max_of_both(10, lambda x:x*2, lambda x:x/2))  # prints 20


def sublist_sum(L):
    """ L is a list whose elements are lists with int elements
    Returns the sum of all int elements. """
    SUM=0
    for i in L:
        SUM+=sum(i)
    return SUM

#print(sublist_sum([[1,2], [4,5,6]])) # prints 18
