# Problem Set 2, hangman.py
# Name: Asilbek Norbekov
# Collaborators: Alone
# Time spent: 

import random
import string

# -----------------------------------
# HELPER CODE
# -----------------------------------

WORDLIST_FILENAME = "words.txt"

def load_words():
    """
    returns: list, a list of valid words. Words are strings of lowercase letters.

    Depending on the size of the word list, this function may
    take a while to finish.
    """
    print("Loading word list from file...")
    wordlist=["apple","banana","car"]
    # inFile: file
    #inFile = open(WORDLIST_FILENAME, 'r')
    # line: string
    #line = inFile.readline()
    # wordlist: list of strings
    #wordlist = line.split()
    print(" ", len(wordlist), "words loaded.")
    return wordlist

def choose_word(wordlist):
    """
    wordlist (list): list of words (strings)

    returns: a word from wordlist at random
    """
    return random.choice(wordlist)

# -----------------------------------
# END OF HELPER CODE
# -----------------------------------


# Load the list of words to be accessed from anywhere in the program
wordlist = load_words()

def has_player_won(secret_word, letters_guessed):
    """
    secret_word: string, the lowercase word the user is guessing
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: boolean, True if all the letters of secret_word are in letters_guessed,
        False otherwise
    """
    for i in secret_word:
        if i not in  letters_guessed:
            return False
    return True
    


def get_word_progress(secret_word, letters_guessed):
    """
    secret_word: string, the lowercase word the user is guessing
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: string, comprised of letters and asterisks (*) that represents
        which letters in secret_word have not been guessed so far
    """
    result=""
    for i in secret_word:
        if i in letters_guessed:
            result+=i
        else:
            result+="*"
    return result
    


def get_available_letters(letters_guessed):
    """
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: string, comprised of letters that represents which
      letters have not yet been guessed. The letters should be returned in
      alphabetical order
    """
    return "".join([x for x in "abcdefghijklmnopqrstuvwxyz"\
 if x not in letters_guessed ])
def help(letters_guessed,secret_word):
    missing_letters=[x for x in secret_word if x not in letters_guessed]
    letters_guessed.append(random.choice(missing_letters))
    print("Help used!")


def hangman():
    """
    secret_word: string, the secret word to guess.
    with_help: boolean, this enables help functionality if true.

    Starts up an interactive game of Hangman.

    * At the start of the game, let the user know how many
      letters the secret_word contains and how many guesses they start with.

    * The user should start with 10 guesses.

    * Before each round, you should display to the user how many guesses
      they have left and the letters that the user has not yet guessed.

    * Ask the user to supply one guess per round. Remember to make
      sure that the user puts in a single letter (or help character '!'
      for with_help functionality)

    * If the user inputs an incorrect consonant, then the user loses ONE guess,
      while if the user inputs an incorrect vowel (a, e, i, o, u),
      then the user loses TWO guesses.

    * The user should receive feedback immediately after each guess
      about whether their guess appears in the computer's word.

    * After each guess, you should display to the user the
      partially guessed word so far.

    -----------------------------------
    with_help functionality
    -----------------------------------
    * If the guess is the symbol !, you should reveal to the user one of the
      letters missing from the word at the cost of 3 guesses. If the user does
      not have 3 guesses remaining, print a warning message. Otherwise, add
      this letter to their guessed word and continue playing normally.

    Follows the other limitations detailed in the problem write-up.
    """
    load_words()
    secret_word=choose_word(wordlist)
    print("you have to find ",len(secret_word)," letters word!")
    letters_guessed=[]
    i=10
    while i>0:
        print("Available letters:",get_available_letters(letters_guessed))
        print("Current word:     ",get_word_progress(secret_word, letters_guessed))
        print("You have ",i," guesses!")
        letter=input("Enter a letter: ").lower()
        if letter=="!" and i>=3:
            help(letters_guessed,secret_word)
            i-=3
            if has_player_won(secret_word, letters_guessed):
               return "You Won!"
            continue
            
        if letter in letters_guessed:
             print("You already guessed that letter.")
             continue
        letters_guessed.append(letter)
        if len(letter)!=1 or not letter.isalpha():
             print("Wrong input! Enter only one letter.")
             continue

        else:
            if letter in secret_word:
              print("Correct guess!")
            else:
               if letter in "aeiou":
                   i-=2
                   print("Wrong vowel! -2 guesses")
               else:
                   i-=1
                   print("Wrong consonant! -1 guess")
            if has_player_won(secret_word, letters_guessed):
               return "You Won!"+str(secret_word)
    return "Your guesses have been finished and You Lost! The secret word: "+str(secret_word)
    
print(hangman())   
    



# When you've completed your hangman function, scroll down to the bottom
# of the file and uncomment the lines to test

if __name__ == "__main__":
    # To test your game, uncomment the following three lines.

    # secret_word = choose_word(wordlist)
    # with_help = False
    # hangman(secret_word, with_help)

    # After you complete with_help functionality, change with_help to True
    # and try entering "!" as a guess!

    ###############

    # SUBMISSION INSTRUCTIONS
    # -----------------------
    # It doesn't matter if the lines above are commented in or not
    # when you submit your pset. However, please run ps2_student_tester.py
    # one more time before submitting to make sure all the tests pass.
    pass


    
