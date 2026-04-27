"""s = "abcdefgh"
print(s[3:6])
print(s[3:6:2]) 
print(s[:])
print(s[::-1]) 
print(s[4:1:-2])"""


"""s="car"
s = 'b'+s[1:len(s)]
print(s[1:len(s)+1])"""



#########################################
############### LECTURE tasks ##########################
#########################################


   
#Task 1
############## YOU TRY IT ###############
# Write a program that: 
# * Asks the user for a verb.
# * Prints "I can _ better than you" where you replace _ with the verb.
# * Then prints the verb 5 times in a row separated by spaces.
# For example, if the user enters run, you print:
#     I can run better than you!
#     run run run run run

"""verb=input()
print("I can "+verb+" better than you")
print((5*(verb+" ")))"""





#Task 2
#########################################

# #Example 3 - Newton's Method for cube root
#x = int(input('What x to find the cube root of? '))
# g = int(input('What guess to start with? '))

# print('Current estimate cubed = ', g**3)
# next_g = g - ((g**3 - x)/(3*g**2))
# print('Next guess to try = ', next_g)

############## YOU TRY IT ###############
# Write a program that:
# * Saves a secret number. 
# * Asks the user for a number guess.
# * Prints a bool depending on whether the guess matches the secret.
"""a=8
b=int(input("Try to guess number!"))
if a==b:
    print("You got it!")
else:
    print("Opps!")"""


#Task 3
############## YOU TRY IT ###############
# # Buggy, fix it!
# x = int(input("Enter a number for x: "))
# y = int(input("Enter a different number for y: "))
# if x == y:
#     print(x,"is the same as",y)
# print("These are equal!")



"""x = int(input("Enter a number for x: "))
y = int(input("Enter a different number for y: "))
if x == y:
  print(x,"is the same as",y)
else:
  print("These are diffrent!")"""

#Task 4
#########################################

############## YOU TRY IT ###############
# Write a program that:
# * Saves a secret number. 
# * Asks the user for a number guess.
# * Prints whether the guess is too low, too high, or the same as the secret. 

"""secret=7
a=int(input("Guess one number!:"))
if a<secret:
    print("Too low")
elif a>secret:
    print("Too high")
else:
    print("You got it!")"""

#########################################
############### Home ##########################
#########################################

# Practice 1: What is the value of s1 and s2?
s1 = "a" + "b"

d = "hi"
e = " ana"
s2 = d + 2*e


# Practice 2: What are the substrings of s?
s = "ABC d3f ghi"
s[0:3:1]
s[0:4]
s[8:len(s):3]
s[2::-1]


# Practice 3: What does this print?
# Note that a += b is the same as a = a + b
# answer = ''
# x = 11
# # try with y = 2 and y = 12
# y = 2
# if len(str(x)) == len(str(y)):
#     if y != 0 and x%2 == 1:
#         answer = answer + "x / y is " + str(x/y)
# elif x < y:
#     answer += "\nx is smaller"  # \n inserts a newline character in the string
# else:
#     answer += "\ny is smaller"
# print(answer)



# Practice 4: Uncomment the code below and:
# What does it print when a = 6 and b = "6"
# What does it print when a = "1" and b = 1
# What does it print when a = 3 and b = 3
# What does it print when a = "1" and b = "1"

if ( a == int(b) ):
#     print("int conversion")
# if ( a == int(b) ) and ( str(a) == b ):
#     print("int and str conversion")
# else: 
#     print("interesting")

