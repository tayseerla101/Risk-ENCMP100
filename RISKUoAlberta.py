from PIL import Image
import random

import matplotlib.pyplot as plt

img = Image.open('/Users/rudrapatel/Downloads/WhatsApp Image 2026-10-10 at 16.37.30.jpeg')
plt.margins(x=0,y=0)
plt.imshow(img)

plt.plot(155,110,"w",marker= r"$\text{CROSS}$", ms=20, mew = 0.1, alpha = 0.3)
plt.plot(155,130,"w",marker= r"$\text{CANCER}$", ms=22, mew = 0.1,alpha = 0.3)
plt.plot(155,150,"w",marker= r"$\text{INSTITUTE}$", ms=25,mew = 0.1,alpha = 0.3)
plt.plot(288,90,"w",marker= r"$\text{SOUTH FIELD}$", ms=29,mew = 0.1,alpha = 0.3)
plt.plot(485,110,"w",marker= r"$\text{LISTER}$", ms=18,mew = 0.1,alpha = 0.3)
plt.plot(485,130,"w",marker= r"$\text{CENTRE}$", ms=20,mew = 0.1,alpha = 0.3)
plt.plot(435,300,"w",marker= r"$\text{JUBILEE}$", ms=20,mew = 0.1,alpha = 0.3)
plt.plot(435,320,"w",marker= r"$\text{AUDITORIUM}$", ms=30,mew = 0.1,alpha = 0.3)
plt.plot(385,427.5,"w",marker= r"$\text{ECHA}$", ms=20,mew = 0.1,alpha = 0.3)
plt.plot(290,240,"w",marker= r"$\text{HEATING}$", ms=25,mew = 0.1,alpha = 0.3)
plt.plot(290,260,"w",marker= r"$\text{PLANT}$", ms=20,mew = 0.1,alpha = 0.3)

plt.plot(110,550,"w",marker= r"$\text{CORBETT}$", ms=24,mew = 0.2,alpha = 0.3)
plt.plot(110,570,"w",marker= r"$\text{HALL}$", ms=15,mew = 0.2,alpha = 0.3)
plt.plot(222,565,"w",marker= r"$\text{CBS}$", ms=13,mew = 0.2,alpha = 0.3)
plt.plot(410,555,"w",marker= r"$\text{U ALBERTA}$", ms=34,mew = 0.2,alpha = 0.3)
plt.plot(410,579,"w",marker= r"$\text{HOSPITAL}$", ms=27,mew = 0.2,alpha = 0.3)
plt.plot(566,550,"w",marker= r"$\text{KATZ}$", ms=14,mew = 0.2,alpha = 0.3)
plt.plot(245,715,"w",marker= r"$\text{CPPB}$", ms=18,mew = 0.2,alpha = 0.3)
plt.plot(386.5,715,"w",marker= r"$\text{GARNEAU}$", ms=18,mew = 0.1,alpha = 0.3)
plt.plot(520,700,"w",marker= r"$\text{NEWTON}$", ms=25,mew = 0.2,alpha = 0.3)
plt.plot(520,725,"w",marker= r"$\text{PLACE}$", ms=20,mew = 0.2,alpha = 0.3)

plt.plot(710,153,"w",marker= r"$\text{VARSITY}$", ms=22,mew = 0.2,alpha = 0.3)
plt.plot(710,173,"w",marker= r"$\text{COMMONS}$", ms=25,mew = 0.2,alpha = 0.3)
plt.plot(710,340,"w",marker= r"$\text{VVC}$", ms=22,mew = 0.2,alpha = 0.3)
plt.plot(710,550,"w",marker= r"$\text{EDUCATION}$", ms=30,mew = 0.2,alpha = 0.3)
plt.plot(710,573,"w",marker= r"$\text{CENTRE}$", ms=25,mew = 0.2,alpha = 0.3)
plt.plot(672,710,"w",marker= r"$\text{TC/}$", ms=10,mew = 0.2,alpha = 0.3)
plt.plot(672,730,"w",marker= r"$\text{TEL}$", ms=10,mew = 0.2,alpha = 0.3)
plt.plot(748,715,"w",marker= r"$\text{FAB}$", ms=12,mew = 0.2,alpha = 0.3)
plt.plot(900,625,"w",marker= r"$\text{HUB}$", ms=15,mew = 0.2,alpha = 0.3)
plt.plot(900,543,"w",marker= r"$\text{RUTHERFORD}$", ms=28,mew = 0.2,alpha = 0.3)
plt.plot(915,440,"w",marker= r"$\text{QUAD/}$", ms=18,mew = 0.2,alpha = 0.3)
plt.plot(915,459,"w",marker= r"$\text{CAB}$", ms=12,mew = 0.2,alpha = 0.3)
plt.plot(855,338,"w",marker= r"$\text{SUB}$", ms=14,mew = 0.2,alpha = 0.3)
plt.plot(855,200,"w",marker= r"$\text{NREF}$", ms=17,mew = 0.2,alpha = 0.3)
plt.plot(975,250,"w",marker= r"$\text{ETLC}$", ms=19,mew = 0.2,alpha = 0.3)
plt.plot(1130,220,"w",marker= r"$\text{NINT}$", ms=19,mew = 0.2,alpha = 0.3)
plt.plot(1070,430,"w",marker= r"$\text{CCIS}$", ms=19,mew = 0.2,alpha = 0.3)
plt.plot(1200,530,"w",marker= r"$\text{FOREST}$", ms=23,mew = 0.2,alpha = 0.3)
plt.plot(1200,555,"w",marker= r"$\text{RESERVE}$", ms=27,mew = 0.2,alpha = 0.3)

plt.xticks([])
plt.yticks([])

plt.show()

def roll():
    roll1 = random.randint(1,6)
    roll2 = random.randint(1,6)
    return(roll1,roll2)
Troopspp = 40


No_players = int(input("How many payers are playing(2-6 allowed)?\n"))

player1 = ""
player2 = ""
player3 = ""
player4 = ""
player5 = ""
player6 = ""
play = True
while play:
    if 2<= No_players <=6:
        play = False
        if No_players == 2:
            print("Each player gets %i troops" %Troopspp)
            player1 = input("Player 1 Name:\n")
            player2 = input("Player 2 Name:\n")
        elif No_players == 3:
            print("Each player gets %i troops" %(Troopspp - 5))
            player1 = input("Player 1 Name:\n")
            player2 = input("Player 2 Name:\n")
            player3 = input("Player 3 Name:\n")
        elif No_players == 4:
            print("Each player gets %i troops" %(Troopspp - 10))
            player1 = input("Player 1 Name:\n")
            player2 = input("Player 2 Name:\n")
            player3 = input("Player 3 Name:\n")
            player4 = input("Player 4 Name:\n")
        elif No_players == 5:
            print("Each player gets %i troops" %(Troopspp - 15))
            player1 = input("Player 1 Name:\n")
            player2 = input("Player 2 Name:\n")
            player3 = input("Player 3 Name:\n")
            player4 = input("Player 4 Name:\n")
            player5 = input("Player 5 Name:\n")
        elif No_players == 6:
            print("Each player gets %i troops" %(Troopspp - 20))
            player1 = input("Player 1 Name:\n")
            player2 = input("Player 2 Name:\n")
            player3 = input("Player 3 Name:\n")
            player4 = input("Player 4 Name:\n")
            player5 = input("Player 5 Name:\n")
            player6 = input("Player 6 Name:\n")
            
    else:
        No_players = int(input("Invalid number of players, please enter again\n"))

print("Now each player will roll dice to decide who goes first")
highroll = 0
highroller = ['']
player_list = [player1,player2,player3,player4,player5,player6]
print(player_list)
for x in range(1, No_players+1):
    roll1,roll2 = roll()
    print(str(player_list[x-1]) + " rolled a " + str(roll1 + roll2) )
    if (roll1 + roll2) > highroll:
        highroll = roll1 +roll2
        highroller = list(player_list[x-1])
    elif (roll1 + roll2) == highroll:
        highroller.append(player_list[x-1])

print(highroller)
play = True
while play:
    if len(highroller) == 1:
        play = False
        print(str(highroller[0]) + " rolled the highest die and will start")
    else:
        print('The following players had a tie and will roll again')
        for player in range(0,len(highroller)):
            print(highroller[player])
        highroll = 0
        newhighroller = [""]
        for y in range(0, len(highroller)):
            roll1,roll2 = roll()
            print(str(highroller[y]) + " rolled a " + str(roll1 + roll2))
            if (roll1 + roll2) > highroll:
                highroll = roll1 +roll2
                newhighroller[0] = highroller[y]
            elif (roll1 + roll2) == highroll:
                highroller.append(player_list[y])
        highroller = newhighroller
        print(newhighroller)
            
        
      
    
    













