####################################################
##################### AT HOME ######################
######################################################
# Write code that counts how many unique common characters there are between 
# two strings. For example below, the common characters count is 8: 
# text1 = "may the fourth be with you"
# text2 = "revenge of the sixth"
# Hint, start to write your code with a smaller example, then test it on the above text.

text1 = "may the fourth be with you"
text2 = "revenge of the sixth"
uni=""
for i in list(text1+text2):
    if i in text1 and i in text2 and i not in uni:
        uni+=i
print(len(uni))
print(uni)


