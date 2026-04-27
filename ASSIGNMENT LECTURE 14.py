def find_grades(grades, students):
    g=[]
    for i in students:
        g.append(grades[i])
    return g



d={"Ana":"B","Matt":"C","John":"B","Katy":"A"}
#print(find_grades(d,["Ana","John"]))   #returns ["B","B"]


def find_grades1(grades, students):
    return [grades[x] for x in students]   



d={"Ana":"B","Matt":"C","John":"B","Katy":"A"}
#print(find_grades1(d,["Ana","John"]))   #returns ["B","B"]


def find_in_l(Ld,k):
    d=[k in i for i in Ld]
    if True in d:
        return True
    else:
        return False





d1={1:2,3:4,5:6}
d2={2:4,4:6}
d3={1:1,3:9,4:16,5:25}

#print(find_in_l([d1,d2,d3],2))   #True
#print(find_in_l([d1,d2,d3],25))  #False


def find_in_l1(Ld,k):
    for i in Ld:
        if k in i:
            return True
    return False





d1={1:2,3:4,5:6}
d2={2:4,4:6}
d3={1:1,3:9,4:16,5:25}

#print(find_in_l1([d1,d2,d3],2))   #True
#print(find_in_l1([d1,d2,d3],25))  #False


def find_in_l2(Ld,k):
    d=False
    for i in Ld:
      if k in i:
        d=True
    return d




d1={1:2,3:4,5:6}
d2={2:4,4:6}
d3={1:1,3:9,4:16,5:25}

#print(find_in_l2([d1,d2,d3],2))   #True
#print(find_in_l2([d1,d2,d3],25))  #False


def count_matches(d):
    count=0
    for k,v in d.items():
        if k==v:
            count+=1
    return count


d={1:2,3:4,5:6}
#print(count_matches(d)) # return 0
d1={1:2,"a":"a",5:5}
#print(count_matches(d1)) # return 2



def count_matches(d):
     return len([k for k in d.keys() if k==d[k]])


d={1:2,3:4,5:6}
#print(count_matches(d)) # return 0
d1={1:2,"a":"a",5:5}
#print(count_matches(d1)) # return 2







######################################################
############## AT HOME ###################
######################################################

def is_inverse(d1, d2):
    """ d1 and d2 are dicts 
    Assume values of d1 and d2 are unique and immutable
    Returns True if d1's keys are values in d2 and d1's 
    values are keys in d2 """
    if len(d1)!=len(d2):
        return False

    d=[]
    for k,v in d1.items():
        if v in d2:
            if d2[v]==k:
                d.append(True)
            else:
                d.append(False)
        else:
                d.append(False)
    if False not in d:
        return True
    else:
        return False

d1 = {1:2, 3:4}
d2 = {2:1, 4:3}
#print(is_inverse(d1, d2))  # prints True

d1 = {1:2, 3:4}
d2 = {2:1, 4:3, 5:6}
#print(is_inverse(d1, d2))  # prints False
 
d1 = {1:2, 3:4}
d2 = {1:2, 2:1}
#print(is_inverse(d1, d2))  # prints False


def add_to_d(d, L):
    """ d is a dict
        L is a list of tuples
    Mutates d with new entries whose key is the first element of a 
    tuple in L and the associated value is the second element of a 
    tuple in L. If the key is already in d, do nothing to its value. 
    If the key cannot be added, raise a ValueError. Returns None. """
    try:
     for i in range(len(L)):
        if L[i][0] not in d:
            d.update({L[i][0]:L[i][1]})
     return d
    except:
       raise ValueError 
    
d = {}
L = [(1,2), (3,4)]
d=add_to_d(d, L)
print(d)   # d is mutated to be {1: 2, 3: 4}

d = {1:1}
L = [(1,2), (3,4)]
add_to_d(d, L)
print(d)   # d is mutated to be {1: 1, 3: 4}

d = {1:1}
L = [(3,4), ([1,2,3], 5)]
add_to_d(d, L)   
# # raises a ValueError because its trying to add a list (mutable obj) as key



