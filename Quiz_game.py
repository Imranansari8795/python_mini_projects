
print("Welcome to my Computer Quiz game!")


playing = input("Do you want to play? ")
score = 0
if playing.lower() != "yes":
    print("Okey! you can play later on")
    quit()
    
print("let's start the game :) ")

answer = input("What does GPU stands for? ")

if answer.lower() == "graphics processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does RAM stands for? ")

if answer.lower() == "random access memory":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")
    
answer = input("What does CPU stands for? ")

if answer.lower() == "central processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What does PSU stands for? ")

if answer.lower() == "power supply unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")
    
print("Your got " + str(score) + " question correct!")
print("You got "+ str((score / 4) * 100) + "%.")