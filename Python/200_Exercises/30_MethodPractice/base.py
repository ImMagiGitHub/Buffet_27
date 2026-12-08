#-------------Methods-------------
# This method should return the largest of 3 integers
def largestOfThree(x, y, z):
    # Code here
    if x > y and x > z:
        print("The first number is the biggest!")
    elif y > x and y > z:
        print("The second number is the biggest!")
    elif z > x and z > y:
        print("The third number is the biggest!")


# This method should combine all the words in the list into a sentence with spaces between
def formSentence(wordList):
    # Code here
    sentence = ""
    for o in range(0,len(wordList)):
        sentence = sentence + " " + wordList[o]
    return sentence
# This method should combine all the words in the list in reverse into a sentence with spaces between
def reverseSentence(wordList):
    # Code here
    sentence = ""
    for o in range(len(wordList)-1, -1, -1):
        sentence = sentence + " " + wordList[o]
    return sentence
#--------------Code--------------
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
c = int(input("Enter another number: "))

ans = largestOfThree(a, b, c)
print("The largest of the three numbers is " + str(ans))
print()

words = ["This", "will", "become", "the", "coolest", "sentence", "yahoo"]
sentence = formSentence(words)
print(sentence)

print()
print("The same sentence backwards!")
sentence = reverseSentence(words)
print(sentence)