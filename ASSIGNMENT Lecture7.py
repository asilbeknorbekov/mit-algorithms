#Lecture Task-1
"""def divide_evenly(a,b):
    return a%b==0
print(divide_evenly(10,3))
print(divide_evenly(195,13))"""

#Lecture Task-1
"""def sum_of_odds(a,b):
    sum_odds=0
    for i in range(a,b+1):
        if i%2!=0:
            sum_odds+=i
    return sum_odds
print(sum_of_odds(2,4))
print(sum_of_odds(2,7))"""


#HOME TASKS


############## YOU TRY IT ###################
# Write code that satisfies the following specification:
# Hint, use paper and pen for a strategy before coding!
def is_palindrome(s):
    """ s is a string
    Returns True if s is a palindrome and False otherwise
    """
    s=list(s)
    s1=s[::-1]
    return s==s1
#print(is_palindrome("KIYIK"))
#print(is_palindrome("APPLE"))


    

################################################

################################################
################ YOU TRY IT AT HOME #####################
################################################
# 1. Write code that satisfies the following specs:
def keep_consonants(word):
    """ word is a string of lowercase letters
        Returns a string containing only the consonants 
        of word in the order they appear
    """
    constants=""
    for i in word:
        if i not in "aeuio":
            constants+=i
    return constants
        

# For example
#print(keep_consonants("abcd"))  # prints bcd
#print(keep_consonants("aaa"))  # prints an empty string
#print(keep_consonants("babas"))  # prints bbs



# 2. Write code that satisfies the following specs:
def first_to_last_diff(s, c):
    """ s is a string, c is single character string
        Returns the difference between the index where c first
        occurs and the index where c last occurs. If c does not 
        occur in s, returns -1. 
    """
    z=[]
    for i in range(len(s)):
        if s[i]==c:
            z.append(i)
    if z==[]:
      return -1
    else:
      return z[-1]-z[0]

# For example
#print(first_to_last_diff('aaaa', 'a'))  # prints 3
#print(first_to_last_diff('abcabcabc', 'b'))  # prints 6
#print(first_to_last_diff('abcabcabc', 'z'))  # prints -1


