#LECTURE 
"""l=[]
for i in range(11):
    l.append(i)
print(l)

for i in range(11):
   l.remove(i)
print(l)"""



def cout_words(sen):
    s=sen.split(" ")
    return len(s)
#print(cout_words("Hello it's me!"))

def cout_words(sen):
    s=sen.split(" ")
    return sorted(s)
#print(cout_words("Look at this photograph!"))


#######################################
############ AT HOME ###############
#######################################
## Question 1
def finding():
 L1 = ['re']
 L2 = ['mi']
 L3 = ['do']
 L4 = L1 + L2
 L3.extend(L4)
 L3.sort()
 del(L3[0])
 L3.append(['fa', 'la'])
 return L3
#print(finding())

## Question 2
def brunching():
 L1 = ['bacon', 'eggs']
 L2 = ['toast', 'jam']
 brunch = L1
 L1.append('juice')
 brunch.extend(L2)
 return brunch
#print(brunching())

## Question 3. 
def apply_to_each(L, f):
    """ L is a list of numbers 
        f is a list that takes in a number and returns a number
    Mutate L such that you apply function f to every element in L """
    for i in range(len(L)):
        L[i]=f(L[i])
    return L
        

#test = [1,-2,3]
# apply_to_each(test, lambda x: x**2)
# print(test)   # prints [1,4,9]

# test = [-7, 8, 5, -8, -3]
# apply_to_each(test, abs)
# print(test)   # prints [7, 8, 5, 8, 3]


