class Animal(object):
    def __init__(self,name,age):
        self.age=age
        self.name=name
    def __str__(self):
        return "animal:" +str(self.name)+":"+str(self.age)
    def get_age(self):
        return self.age
    def get_name(self):
        return self.name
    def set_age(self,new_age):
        self.age=new_age
    def set_name(self,new_name):
        self.name=new_name
    
"""a= Animal(3)
print(a)
b=Animal(5)
print(b)
print(a.age)
print(b.get_age())

a.set_name("Jim")
b.set_name("Rock")
print(a.get_name())
print(b.get_name())
print(a.name)
print(b.name)"""

"""def anmial_dict(L):
    d={}
    for i in L:
        if type(i)==int and i>=0:
            d[i]=Animal(i)
    return d
L=[5,4,"a",3]
a=anmial_dict(L)
for n,z in a.items():
    print(f"key{n} with a]val {z}")"""




def make_animal(l1,l2):
    people=[]
    for i in range(len(l1)):
        person=Animal(l1[i])
        person.set_name(l2[i])
        people.append(person)
    return people
"""l1=[20,22,21]
l2=["Joni","Mark","Mik"]
people=make_animal(l1,l2)
print(people)
for i in people:
    print(i)"""
class Cat(Animal):
    def speak(self):
        print("meow")
    def  __str__(self):
        return "Cat:" +str(self.name)+":"+str(self.age)
"""cat1=Cat(5)
cat1.set_name("Joni")
print(cat1)
cat1.speak()"""
class Person(Animal):
    tag=0
    def __init__(self,name,age):
        self.name=name
        self.age=age
        self.friends=[]
        self.rid=Person.tag
        Person.tag+=1
    def get_friends(self):
        return self.friends.copy()
    def add_friends(self,fname):
        if fname not in self.friends:
            self.friends.append(fname)
    def speak(self):
        return print("Hello!Bro")
    def age_diff(self,other):
        diff=self.age-other.age
        print(abs(diff),"year differance")
    def __str__(self):
        return "Person:" +str(self.name)+":"+str(self.age)
"""person1=Person("jim",34)
print(person1)
person1.set_name("Jim")
person1.set_age(35)
print(person1)"""


def make_pets(d):
    for p,c in d.items():
        print(p.get_name()+":"+c.get_name())






"""p1=Person("Alan",20)
c1=Cat("Joni", 20)
p2=Person("Ozod",21)
c2=Cat("Nor",2)
d={p1:c1,p2:c2}
make_pets(d)
print(Person.tag)"""


##################################################
######### AT HOME ###############
##################################################
# Write the class Employee as a subclass of Person
class Employee(Person):
    """ An Employee contains an extra data attribute, salary as an int """
    def __init__(self, name, age):
        """ initializes self as a Person with a salary data attribute, initially 0 """
        Person.__init__(self,name, age)
        self.salary=0
        self.records=[0,]
    def get_salary(self):
        """ returns self's salary """
        return self.salary
    def set_salary(self, s):
        """ s is an int
        Sets self's salary data attribute to s """
        self.salary=s
        self.records.append(self.salary)
    def salary_change(self, n):
        """ n is an int (positive or negative)
        Adds n to self's salary. If the result is negative, sets 
        self's salary to 0. Otherwise sets self's salary to the new value. """
        self.salary=self.salary+n
        if self.salary<0:
            self.salary=0
        self.records.append(self.salary)
    def has_friends(self):
        """ Returns True if self's friend list is empty and False otherwise """
        return len(self.friends)!=0    
    def past_salaries_list(self):
        """ Keeps track of all salaries self has had in the order they've changed. 
        i.e. whenever the salary changes, keep track of it.
        Hint: you may need to add an additional data attribute to Employee.
        Returns a copy of the list of all salaries self has had, in order. """
        return self.records.copy()
    def past_salary_freq(self):
        """ Returns a dictionary where the key is a salary number and the 
        value is how many times self's salary has changed to that number. """
        dic={}
        for i in self.records:
            if i not in dic:
                dic[i]=1
            else:
                dic[i]+=1
        return dic
            

# # For example:
e = Employee("ana", 35)
print(e.get_salary())   # prints 0
e.set_salary(1000)
print(e.get_salary())   # prints 1000
e.salary_change(2000)
print(e.get_salary())   # prints 3000
e.salary_change(-50000)
print(e.get_salary())   # prints 0
print(e.has_friends())  # prints False
e.add_friends("bob")
print(e.has_friends())  # prints True
print(e.past_salaries_list())  # prints [0, 1000, 3000, 0]
print(e.past_salary_freq())  # prints {0: 2, 1000: 1, 3000: 1}


# Write a function that meets this specification
def counts(L):
    """ L is a list of Employee and Person objects 
    Returns a tuple of a count of:
      * how many Person objects are in L
      * how many Employee objects are in L 
      * the number of unique names among Employee and Person objects """
    countp,counte,countn=0,0,0
    names=[]
    for i in L:
        if type(i)==Person:
            countp+=1
        elif type(i)==Employee:
            counte+=1
        if i.get_name() not in names:
            countn+=1
            names.append(i.get_name())
    return(countp,counte,countn)

"""# For example:
# make employees and people
L = []
L.append(Person('ana',8))
L.append(Person('bob',25))
L.append(Employee('ana',35))
L.append(Employee('cara',18))
L.append(Employee('dan',53))
# # call function
print(counts(L))    # prints (2,3,4)"""

        

