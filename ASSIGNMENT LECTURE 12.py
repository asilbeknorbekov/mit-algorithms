########## YOU TRY IT AT HOME #############
## Write a list comprehension expression that uses a list named L.
# It makes a new list whose elements are the middle 
# character of strings whose length is 3. 

# If L = ['abc', 'm', 'p', 'xyz', '123', 57]
# It makes ['b', 'y', '2']
L = ['abc', 'm', 'p', 'xyz', '123', 57]


## There is a file lec12_wordle.py that is buggy!
## Try to fix the code to play the game correctly
###################################
def middle_el(L):
    return [e[1] for e in L if len(str(e))==3 and type(e)==str]
L = ['abc', 'm', 'p', 'xyz', '123', 57]
print(middle_el(L))


