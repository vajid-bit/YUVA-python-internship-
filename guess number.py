import random
print("<<!!  guess the number game  !!>>")
print("\nguess the number between 1 to 100\n")
number=random.randint(1,100)
attempts=0
guess=0
while(guess!=number):
  guess=int(input())
  attempts+=1
  if guess > number :
    print ("too high")
  else:
    print("toolow")
  
print("WINNER")
print(guess,"number is correct ")
print("guess attempts=",attempts)