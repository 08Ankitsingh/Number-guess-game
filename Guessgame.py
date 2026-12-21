import random

def play_game():
     lucky_num =random.randint(1,50)

     while True:
          user_guess = int(input("Guess the lucky number!:"))
          if user_guess == lucky_num:
               print("You guessed it right!/nYou won")
               break
          elif user_guess < lucky_num:
               print("Too low!/n Guess higher")
          else:
               print("Too High!/nGuess lower") 
     print("Thankyou for playing !")    

play_game()                    