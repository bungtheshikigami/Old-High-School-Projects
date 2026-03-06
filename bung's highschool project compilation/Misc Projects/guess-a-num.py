import random
import math
import webbrowser


def start():                            #the beginning, only asks for your name

        print("Welcome to Guess-A-Number!")
        #I HATE ASCII ART, I HATE IT I HATE IT I HATE IT I HATE, WHY CAN'T IS JUST WORK. ALL I WANTED WAS THIS: https://i.kym-cdn.com/photos/images/newsfeed/000/173/784/yukkuri.png
        print("The game where you fail miserably!")
        
def player():
        print()
        name = input("Enter your name: ")
        print()
        return name

def player_allow(name):
        print("Nice to meet you " + name + ", Hope you're ready to suffer!")
        

        


def game():      #selection of the gamemode, selection is for choosing what gamemode will be called by the def execution
         

         print("Select a mode please!")
         selection = input("Normal | Hard | Lunatic | Easy Modo | Custom : ")
         print()
         return selection



def play(name, low, high, limit):        #This is a skeleton of the game, can be modified by executing specific calls or modifed by player in the custom gamemode
        num = random.randint(low, high)
        num_guesses = 0
        
        print("Ok " + name + " I am thinking of a number from " + str(low) + " to " + str(high) +".")
        print()
        print("You have " + str(limit) + " guesses to figure it out")



        win = False



        while win == False and num_guesses < limit:
            guess = input("Take a guess: ")
            guess = int(guess)

            num_guesses += 1

            if guess < num:
                print("You guessed too low. " + str(num_guesses) + " guess(es) made.")

            elif guess > num:
                print("You guessed too high. " + str(num_guesses) + " guess(es) made.")

            else:
                win = True



        if win == True:
            print()
            print("You got it!")

        else:
            print("You ran out of guesses.")
            print()
            print("The answer was " + str(num) +"")
            print()
            print("You suck.")





def play_again(name):                   #loop structure for continued play
        answer = input("Want to play again " + name + "? (y/n): ")

        if answer == 'n':
            return False

        else:
            return True
                
        


              
def end(name):
      print("Thanks for playing " + name + "!")
    


#Execution branch of the game, any answers for gamemode will be compared to here and called for accordingly
start()

renaming = True

while renaming == True:                 #No regrets

        player_name = player()

        if player_name == "sans" or player_name == "Sans":
                print("Sorry kid, can't have you do that...")
                webbrowser.open_new("https://i.ytimg.com/vi/wZS7rZPFXis/maxresdefault.jpg")

        elif player_name == "ralsei" or player_name == "Ralsei":
                print("Hey! The fluffy goat boy isn't dead just yet...")
                webbrowser.open_new("https://media.discordapp.net/attachments/484503828184694805/624399451196358657/unknown.png")

        elif player_name == "jevil" or player_name == "Jevil":
                print("PICK UP THE DISCORD CALL!!")
                webbrowser.open_new("https://media.discordapp.net/attachments/614277255790854145/624399926666854400/Dttxi6eUwAA97HQ.png?width=726&height=499")

        elif player_name == "curly" or player_name == "Curly":
                print("You like cute machine gun-wielding robot girls, huh?")
                webbroser.open_new("https://media.discordapp.net/attachments/484503828184694805/624405223791656961/WAAPWHMt5Ez3S8kgsANX4vtBoHHzhlInPzA2dnPgTNI1F5I1qgQcFk5shmkHREYPANo9ILmxq4YcDOleWCw9Pwg1k4LjtSas4XBk.png")
                
        elif player_name == "sundowner" or player_name == "Sundowner":
                print("LIKE THE GOOD 'OL DAYS AFTER 9/11")
                webbrowser.open_new("https://www.youtube.com/watch?v=xu6gmQCljfo")

        elif player_name == "armstrong" or player_name == "Armstrong":
                print("Wanna know why! 'Cause I have a cream!... That one day every person in this nation will have their own recipe!")
                webbrowser.open_new("https://youtu.be/dN7aTj3hm7I?t=38")

        elif player_name == "felix argyle" or player_name == "Felix Argyle":
                print("Do you enjoy looking at that stuff?")
                webbrowser.open_new("https://media.discordapp.net/attachments/484503828184694805/624393364942356517/Felix_look_at.png?width=481&height=499")

        elif player_name == "donkey kong" or player_name == "Donkey Kong":
                print("Not funny, didn't laugh.")
                webbrowser.open_new("https://youtu.be/RcP91tQ4ZSM")
                
        elif player_name == "leo luster" or player_name == "Leo Luster":
                print("Man it hurts to be this hip.")
                webbrowser.open_new("https://youtu.be/m9B0-HFkpT4")

        elif player_name == "robotnik" or player_name == "Robotnik":
                print("I've come to make an announcement, Shadow the hedgehog is a...")
                
        elif player_name == "balrog" or player_name == "Balrog":
                print("So, are you gonna fight me?")
                webbrowser.open_new("https://youtu.be/MKRCbGdiLLQ")

        elif player_name == "susie" or player_name == "Susie":
                print("Say Kris, h o w  a b o u t  I  v o r e  y o u? Nah, you have a good mother Kris. It be a shame to make her cringe that hard.")
                webbrowser.open_new("https://media.discordapp.net/attachments/484503828184694805/624395490015969285/susie_devil_trigger_1.PNG")

        elif player_name == "reimu" or player_name == "Reimu":
                print("Your waifu is garbage robotnik and you should be ashamed of yourself")
                webbrowser.open_new("https://streamable.com/bk9tr")

        else:
                 renaming = False
                 player_allow(player_name)
        

again = True

while again == True:

        gamemode = game()
                                    

        if gamemode == "Normal" or gamemode == "normal":              #standard
                play(player_name, 1, 10, math.ceil(math.log2(10)))

        elif gamemode == "Hard" or gamemode == "hard":                 #Meh
                play(player_name, 1, 100, 5)
         
        elif gamemode == "Lunatic" or gamemode == "lunatic":            #harsh 
                 play(player_name, 1, 1000, 5)

        elif gamemode == "Easy Modo" or gamemode == "easy modo" or gamemode == "Easy" or gamemode == "easy":           #The fun mode
                 print("Wow, you want the game to be easier? Here, let me give you a thousand guesses")
                 webbrowser.open_new("https://youtu.be/Kc8GNaED3Ok")
                 play(player_name, 1, 1000000, 1000)
                 easy_lose = False

        elif gamemode == "Custom" or gamemode == "custom":              #player customizable
                high = input("Type in the maximum number: ")
                high = int(high)
                print()
                limit = input("Type in your guess limit: ")
                limit = int(limit)
                play(player_name, 1, high, limit)
                
        again = play_again(player_name)


        

end(player_name)
   

