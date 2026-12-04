import matplotlib.pyplot as plt
import numpy as np

#%%Tutorial

#Prints tutorial
def tutorial():
    print("-"*109)
    print(" "*47+"\033[37mINTRODUCTION\033[0m")
    print("In the classic 'RISK UoALBERTA‘ game of military strategy, you are battling to conquer the University Campus. To win, you must launch daring attacks, defend yourself on all fronts, and sweep across vast subsections with boldness and cunning. But remember, the dangers, as well as the rewards, are high. Just when the campus is within your grasp, your opponent might strike and take it all away!")
    print(" "*50+"\033[37mSETUP\033[0m")
    print("1. Select the number of players (2–6). The number of players determines how many infantry units each player starts with.")
    print("2. Roll dice. Whoever rolls the highest number takes one Infantry piece from his or her pile and places it onto any territory on the board, thus claiming that territory.")
    print("3. Everyone in turn places one army onto any unoccupied territory. Continue until all 27 territories have been claimed.")
    print("4. After all 27 territories are claimed, each player in turn places one additional army onto any territory he or she already occupies. Continue in this way until everyone has run out of armies. There is no limit to the number of armies you may place onto a single territory.")
    print(" "*50+"\033[37mPLAYING\033[0m")
    print("Each of your turns consists of three steps, in this order:")
    print("1. Getting and placing new armies;")
    print("At the beginning of each turn, you'll add new armies to your territoies based on depending on: no. of territories you occupy and no. of subsection you control")
    print("")
    print("2. Choose whether to attack;")
    print("You may attack an adjacent territory connected to one of your own territories on the map. You must have at least 2 infantry in the attacking territory. Announce both territories and roll the dice against the defending player.")
    print("Attacker: Roll 1–3 dice, with at least 1 more infantry than the number of dice rolled.")
    print("Defender: Roll 1–2 dice, with at least 2 infantry to roll 2 dice.")
    print("Resolve the battle: Compare the highest dice. The lower roll loses 1 infantry; ties go to the defender. If both players rolled multiple dice, compare the next-highest pair as well.")
    print("You may attack multiple territories or stop attacking at any time. If you choose not to attack, proceed to fortification.")
    print("In a tie, the defender wins. The attacker can lose a maximum of 2 armies per roll.")
    print("Capturing territories: After defeating the last defending army, occupy the territory immediately with at least as many armies as dice rolled in your last battle. Always leave at least one army behind in the territory you attacked from.")
    print("Ending your attack: Stop attacking whenever you wish.")
    print("3. Fortifying your position.")
    print("You may end your turn with a free move, even without attacking. Move any number of armies from one territory to one adjacent territory, leaving at least one army behind. Try to reinforce borders where they’ll be useful for future attacks.")
    print("LETS START: CONQUER THE UoAlberta!")
    print(" "*47+"\033[37mWINNING\033[0m")
    print("The winner is the first player to eliminate every opponent by capturing all 27 territories on the board.")
    print("")
    print("LETS START: CONQUER THE UoAlberta!")

#%%Game Functions
class territory():
    def __init__(self,name,colorzone,pos,neighbour,owner=None):
        """
        

        Parameters
        ----------
        name : str
        colorzone : str
        pos : tuple(float,float...)
        neighbour : tuple(int,int...)
        owner : Player, optional
             The default is None.

        Returns
        -------
        None
        """
        self.__name=name
        self.__owner=owner
        self.__pos=pos
        self.__colorzone=colorzone
        self.__neighbour=neighbour
    def getOwner(self):
        """
        

        Returns
        -------
        Player
        """
        return self.__owner
    def getColorzone(self):
        """
        

        Returns
        -------
        str
        """
        return self.__colorzone
    def changeOwner(self,newowner):
        """
        

        Parameters
        ----------
        newowner : Player

        Returns
        -------
        None
        """
        if self.__owner!=None:
            self.__owner.delTerritory(self)
        self.__owner=newowner
        self.__owner.addTerritory(self)
    def getNeighbour(self):
        """
        

        Returns
        -------
        tuple(int,int,int...)
        """
        return self.__neighbour
    def getTroopcount(self):
        """
        

        Returns
        -------
        int
        """
        if self.__owner!=None:
            return self.__owner.army.getTroopcount(self)
        else:
            return 0
    def getPos(self):
        """
        

        Returns
        -------
        tuple(float,float...)
        """
        return self.__pos

class army():
    def __init__(self,troopcount):
        """
        

        Parameters
        ----------
        troopcount : int

        Returns
        -------
        None
        """
        self.__troops={"undefined":troopcount}
        self.__troopcount=troopcount
    def addTroop(self,territory,count):
        """
        

        Parameters
        ----------
        territory : territory
        count : int

        Returns
        -------
        None
        """
        try:
            self.__troops[territory]+=count
        except KeyError:
            self.__troops[territory]=count
        self.__troopcount+=count
    def delTroop(self,territory,count):
        """
        

        Parameters
        ----------
        territory : territory
        count : int

        Returns
        -------
        None
        """
        self.__troops[territory]-=count
        self.__troopcount-=count
    def moveTroop(self,initialterritory,finalterritory,count):
        """
        

        Parameters
        ----------
        initialterritory : territory
        finalterritory : territory
        count : int

        Returns
        -------
        None
        """
        try:
            self.__troops[initialterritory]-=count
            self.__troops[finalterritory]+=count
        except KeyError:
            self.__troops[initialterritory]-=count
            self.__troops[finalterritory]=count
    def getTroopcount(self,territory):
        """
        

        Parameters
        ----------
        territory : territory

        Returns
        -------
        int
        """
        if territory=="*":
            return self.__troopcount
        else:
            return self.__troops[territory]

class Player():
    def __init__(self,name,color,troopcount):
        """
        

        Parameters
        ----------
        name : str
        color : str
        troopcount : int

        Returns
        -------
        None
        """
        self.__name=name
        self.__color=color
        self.army=army(troopcount)
        self.__territory=[]
    def getName(self):
        """
        

        Returns
        -------
        str
        """
        return self.__name
    def getColor(self):
        """
        

        Returns
        -------
        str
        """
        return self.__color
    def getTerritories(self):
        """
        

        Returns
        -------
        list(territory)
        """
        return self.__territory
    def addTerritory(self,territory):
        """
        

        Parameters
        ----------
        territory : territory

        Returns
        -------
        None
        """
        self.__territory.append(territory)
        self.army.addTroop(territory, 0)
    def delTerritory(self,territory):
        """
        

        Parameters
        ----------
        territory : territory

        Returns
        -------
        None
        """
        self.__territory.remove(territory)
        
def rollDice(count,descending=True):
    """

    Parameters
    ----------
    count : int
    descending : bool, optional
        DESCRIPTION. The default is True.

    Returns
    -------
    numpy.array
    """
    rolls=np.random.randint(1,7,count)
    if descending:
        return np.sort(rolls,descending=True).tolist()
    else:
        return np.sort(rolls).tolist()

def playerReorder(players,nextplayer):
    """

    Parameters
    ----------
    players : list[Player, Player...]
    nextplayer : TYPE
        

    Returns
    -------
    list[Player,Player...]
        reordered player list
    """
    newplayers=[]
    for _ in range(len(players)):
        index=(_+players.index(nextplayer))%len(players)
        newplayers.append(players[index])   
    return newplayers

def validInput(values,msg,errormsg,rangebool=False,incluisive=True):
    """
    values should be a string. If string, the input value cannot equal it.
        or list/tuple of the structure(lower,Upper)
    msg is the input message
    errormsg is the error message
    if rangebool is True, ,this allows for all real values to be allowed, not just integers. If False, it will only allow integers.
    inclusive = whether or no the boundary limits should be included
    """    
    if type(values)==str:
        while True:
            try:
                valueinp=input(msg)
                if valueinp==values:
                    print(errormsg)
                    continue
                break
            except Exception:
                print(errormsg)
                continue
        return valueinp
    if incluisive:
        inclusive=1
    else:
        inclusive=0
    while True:
        try:
            valueinp=float(input(msg))
            if not rangebool:
                if valueinp in range(values[0],values[1]+inclusive):
                    break
                print(errormsg)
                continue
            else:
                if inclusive==1:
                    if values[0]<=valueinp and valueinp<=values[1]:
                        break
                    print(errormsg)
                    continue
                else:
                    if values[0]<=valueinp and valueinp<=values[1]:
                        break
                    print(errormsg)
                    continue
        except Exception:
            print(errormsg)
            continue
            
    if not rangebool:
        valueinp=int(valueinp)
    return valueinp

#initial diceroll to see who starts
def initialdiceroll(players):
    """
    
    Parameters
    ----------
    players : list[Player,Player...]
        

    Returns
    -------
    players : list[Player,Player...]
                list reordered
    highroller : Player
                    Highest roller 
    """
    #rolling dice to start
    highroller=None
    highroll=0
    draw=False
    for player in players:
        roll=rollDice(2)
        if np.sum(roll)>highroll:
            draw=False
            highroll=np.sum(roll)
            highroller=player
        elif np.sum(roll)==highroll:
            draw=True
            highroller=[player,highroller]
        print(f"{player.getName()} rolled a {np.sum(roll)}")
    
    #rolling dice again if a draw happens
    while draw:
        highroll=0
        print(f"A draw occurred between {highroller[0].getName()} and {highroller[1].getName()}.")
        print("Rerolling")
        for player in highroller:
            roll=rollDice(2)
            if np.sum(roll)>highroll:
                if highroll!=0:
                    draw=False
                highroll=np.sum(roll)
                highroller=player
            elif np.sum(roll)==highroll:
                highroller=[player,highroller]
            else:
                draw=False
            print(f"{player.getName()} rolled a {np.sum(roll)}")
            
            
    #printing result on who will start
    print(f"{highroller.getName()} rolled the highest and will start.")
    return playerReorder(players, highroller)
#Initial the players 
def playerInitialise(No_players):
    """

    Parameters
    ----------
    No_players : int
        Number of players

    Returns
    -------
    list[Player, Player...]
        
    """
    colors=["r","b","k","g","y","w"]
    colorsfull={"w":"White",
                "y":"Yellow",
                "g":"Green",
                "k":"Black",
                "b":"Blue",
                "r":"Red"}
    players=[]
    Troopspp = 25 #25

    #populating player list and asking for player names
    plrs = []
    for plr in range(1,No_players+1):
        name=validInput("",f"Player {plr} Name:\n","Invalid, please enter a name. ")
        while name in plrs:
            name=validInput("",f"Please be original Player {plr}, try again:\n","Invalid, please enter a name. ")   
        plrs.append(name)
        players.append(Player(name , colorsfull[colors.pop()], Troopspp-5*(No_players-2)))
    print(f"Each player gets {Troopspp-5*(No_players-2)} infantries to start.")
    #displaying all players with their respective colors
    for player in players:
        print(f"{player.getName():<15} : {player.getColor():>5}")
    print("Now each player will roll dice to decide who goes first")
    return players

# Allowing users to claim territories at the start of the game 
def place_troops(players,emp=False):
    """

    Parameters
    ----------
    players : list[Player, Player...]
    
    emp : bool, optional
        The default is False.

    Returns
    -------
    None
    """
    if emp:
        print("Claim all empty terrirtories")
        emp_terr = [_ for _ in TERRITORY_DATA]
        #Initial place to fill all terittories
        while len(emp_terr) != 0:
            for player in players:
                if len(emp_terr)==0:
                    players=playerReorder(players, player)
                    break
                print(player.getName() + "'s turn")
                capt_terr = validInput((0,len(TERRITORY_DATA)),"Choose number corresponding to territory you would like to capture? ",f"Please choose a number between 1 and {len(TERRITORY_DATA)}. ")
                while not(capt_terr in emp_terr):
                    capt_terr = validInput((0,len(TERRITORY_DATA)),"Territory already captured, please try again. ",f"Please choose a number between 1 and {len(TERRITORY_DATA)} corresponding to an unoccupied territory." )
                
                TERRITORY_DATA[capt_terr].changeOwner(player)
                player.army.moveTroop("undefined", TERRITORY_DATA[capt_terr], 1)
                drawMap()
                emp_terr.remove(capt_terr)            
        print("All territories occupied, distribute remaining troops to owned territories")
    #After all are full
    Done=False
    while not Done:
        for player in players:
            if player.army.getTroopcount("undefined") == 0:
                Done=True
                break
            if len(players)!=1:
                print(player.getName() + "'s turn")
                count=1
            else:
                print(f"Troops left: {player.army.getTroopcount('undefined')}")
            capt_terr = validInput((1,27), "Choose number corresponding to territory you would like to add troop(s) to. ", "Invalid territory ")
            while TERRITORY_DATA[capt_terr].getOwner() != player:
                print("You dont own this territory. Choose a number corresponding to a territory that you own and would like to add troop(s) to.")
                capt_terr = validInput((1,27), "Choose number corresponding to territory you would like to add troop(s) to. ", "Invalid territory ")
            if len(players)==1:
                count=validInput((1,player.army.getTroopcount("undefined")), "How many troops do you want to place. ", "Not a valid number of troops to place. Please only place the amount of troops you have left. ")
            
            player.army.moveTroop("undefined", TERRITORY_DATA[capt_terr], count)
            drawMap()

# Moving troops from one territory to another 
def Movetroops(player):
    """

    Parameters
    ----------
    player : Player

    Returns
    -------
    int
        
    """
    start = validInput((0,27), "Which territory would you like to move your troops from? ", "Invalid territory number ")
    while start==0 or TERRITORY_DATA[start] not in player.getTerritories() or player.army.getTroopcount(TERRITORY_DATA[start]) <= 1 :
        if start == 0:
            return 0
        start = validInput((0,27), "You dont own the territory or don't have enough troops. ", "Invalid territory number ") 
    end = validInput((0,27), "Which teritorry would you like to move your troops to? ", "Invalid territory number ")
    while end == 0 or TERRITORY_DATA[end] not in player.getTerritories() or start==end:
        if end == 0:
            return 0
        end = validInput((0,27), "You dont own the territory or it cant be the same as the starting territory. ", "Invalid territory number ")      
    noTroops = validInput((1,player.army.getTroopcount(TERRITORY_DATA[start]) - 1), "How many troops you would like to move? ", "Invalid number of troops ")
    newTd = TERRITORY_DATA.copy()
    found = False
    neighset = {start}
    while found == False and len(neighset) != 0:
        for terr in neighset.copy():
            for neighbour in TERRITORY_DATA[terr].getNeighbour():
                if (TERRITORY_DATA[neighbour] in player.getTerritories()) and (neighbour in newTd):
                    neighset.add(neighbour)                                       
            neighset.remove(terr)
            newTd.pop(terr)
            if end in neighset:
                found = True
    if found == True:
        player.army.moveTroop(TERRITORY_DATA[start],TERRITORY_DATA[end],noTroops)
    else:
        print("No route")
        return 0
    drawMap()
    return 0

#Attacking an enemy territory                
def Attack(player):
    """

    Parameters
    ----------
    player : Player
        

    Returns
    -------
    int
        
    """
    playerterr=validInput((0,27), "What territory do you want to USE to attack ", "Invalid territory number ")
    while playerterr==0 or TERRITORY_DATA[playerterr].getOwner()!=player or player.army.getTroopcount(TERRITORY_DATA[playerterr])<2:
        if playerterr==0:
            return 0
        if TERRITORY_DATA[playerterr].getOwner()!=player:
            print("You dont own that terriritory.")
        elif player.army.getTroopcount(TERRITORY_DATA[playerterr])<2:
            print("You need atleast 2 troops in this territory to attack.")
        playerterr=validInput((0,27), "What territory do you want to USE to attack ", "Invalid territory number ")
    oppterr=validInput((0,27), "What territory do you want to ATTACK ", "Invalid territory number ")
    while oppterr==0 or TERRITORY_DATA[oppterr].getOwner()==player or (oppterr not in TERRITORY_DATA[playerterr].getNeighbour()):
        if oppterr==0:
            return 0
        if TERRITORY_DATA[oppterr].getOwner()==player:
            print("You cant attack yourself")
        elif oppterr not in TERRITORY_DATA[playerterr].getNeighbour():
            print("This territory doesnt neighbour the chosen territory used to attack")
        oppterr=validInput((0,27), "What territory do you want to ATTACK. ", "Invalid territory number ")
    attacking=True
    while attacking:
        maxattacktroops=player.army.getTroopcount(TERRITORY_DATA[playerterr])-1
        if maxattacktroops>3:
            maxattacktroops=3
        attackingtroops=validInput((1,maxattacktroops),"How many troops to attack? ","Invalid input, ensure you have chosen enough troops such that atleast one remains behind(Maximum of 3 troops at a time). ")
        maxdefendingtroops=TERRITORY_DATA[oppterr].getOwner().army.getTroopcount(TERRITORY_DATA[oppterr])
        if maxdefendingtroops>2:
            maxdefendingtroops=2
        defendingtroops=validInput((1,maxdefendingtroops),f"{TERRITORY_DATA[oppterr].getOwner().getName()}, How many troops to defend? ","Invalid input, maximum of 2 at a time, or you may not have the number of troops specified ")    
        attackingdice=rollDice(attackingtroops)
        defendingdice=rollDice(defendingtroops)
        results=[[f"Attacker ({player.getName()})",f"Defender ({TERRITORY_DATA[oppterr].getOwner().getName()})","Result"]]
        while len(attackingdice)<len(defendingdice):
            attackingdice.append("-")
        while len(attackingdice)>len(defendingdice):
            defendingdice.append("-")
        for roll in range(max(attackingtroops,defendingtroops)):
            results.append([attackingdice[roll],defendingdice[roll],"Discarded"])
        stats={"Attacker":0,"Defender":0}#troops lost
        for roll in range(min(attackingtroops,defendingtroops)):
            if attackingdice[roll]>defendingdice[roll]:
                results[roll+1][2] = f"Attacker ({player.getName()}) won"
                stats["Defender"]+=1
                TERRITORY_DATA[oppterr].getOwner().army.delTroop(TERRITORY_DATA[oppterr],1)
            elif attackingdice[roll]==defendingdice[roll]:
                results[roll+1][2] = "Draw"
                stats["Attacker"]+=1
                player.army.delTroop(TERRITORY_DATA[playerterr],1)
            else:
                results[roll+1][2] = f"Defender ({TERRITORY_DATA[oppterr].getOwner().getName()}) won"
                stats["Attacker"]+=1
                player.army.delTroop(TERRITORY_DATA[playerterr],1)
        for row in results:
            print(f"{row[0]:<20} {row[1]:^20} {row[2]:>20}")
        print("Troops lost")
        for stat in stats:
            print(stat, stats[stat])
        print()
        if player.army.getTroopcount(TERRITORY_DATA[playerterr])-1==0:
            print("Cant attack anymore, no more troops left to attack")
            return 0
        if TERRITORY_DATA[oppterr].getOwner().army.getTroopcount(TERRITORY_DATA[oppterr])==0:
            print("Attack won")
            TERRITORY_DATA[oppterr].changeOwner(player)
            player.army.moveTroop(TERRITORY_DATA[playerterr],TERRITORY_DATA[oppterr],attackingtroops)
            return 0
        drawMap()
        print()
        print("Continue attacking?")
        print("1)Yes")
        print("2)No")
        choice=validInput((1,2), "", "Invalid choice, Please enter 1 for yes, 2 for no. ")
        if choice == 2:
            attacking=False
            return 0
                       
#%%Territory data       
TERRITORY_DATA = {1:territory('Cross Cancer Institute', 'Red', (155, 130),(2,6)),
                  2:territory('South Field', 'Red', (288, 95),(1,6,3)),
                  3:territory('Lister Centre', 'Red', (485, 120),(2,6,4,14)),
                  4:territory('Jubilee Auditorium', 'Red', (435, 310),(3,5,6,15)),
                  5:territory('ECHA', 'Red', (335, 447.5),(6,4,9)),
                  6:territory('Heating Plannt', 'Red', (290, 250),(1,2,3,4,5)),
                  7:territory('Corbett Hall', 'Blue', (100, 570),(8,11)),
                  8:territory('CBS', 'Blue', (242, 570),(7,9,11)),
                  9:territory('U Alberta Hospital', 'Blue', (400, 570),(5,8,10,12,13)),
                  10:territory('Katz', 'Blue', (590, 570),(9,13,16)),
                  11:territory('CPPB', 'Blue', (245, 730),(7,8,12)),
                  12:territory('Garneau', 'Blue', (386.5, 730),(11,9,13)),
                  13:territory('Newton Place', 'Blue', (520, 725),(9,10,12,17)),
                  14:territory('Varsity Commons', 'Green', (710, 178),(3,15,23)),
                  15:territory('VVC', 'Green', (710, 340), (4,14,22,23,16)),
                  16:territory('Education Centre', 'Green', (710, 561),(10,15,22,20,19,18,17)),
                  17:territory('TEL', 'Green', (672, 720),(13,16,18)),
                  18:territory('FAB', 'Green', (748, 715),(16,17,19)),
                  19:territory('HUB', 'Green', (900, 650),(16,18,20,26,27)),
                  20:territory('Rutherford', 'Green', (900, 580),(16,19,21,22,26)),
                  21:territory('Quad/CAB', 'Green', (915, 465),(20,22,24,26)),
                  22:territory('SUB', 'Green', (850, 350),(15,16,20,21,24,23)),
                  23:territory('NREF', 'Green', (850, 200),(14,15,22,24)),
                  24:territory('ETLC', 'Green', (975, 250),(23,22,21,26,25)),
                  25:territory('NINT', 'Green', (1130, 220),(24,26,27)),
                  26:territory('CCIS', 'Green', (1070, 430),(19,20,21,24,25,27)),
                  27:territory('Forest Reserve', 'Green', (1200, 542),(19,26,25))}

Colorzones={"Red":[],"Blue":[],"Green":[],"rewards":{"Red":3,"Blue":4,"Green":7}}
for terr in TERRITORY_DATA:
    Colorzones[TERRITORY_DATA[terr].getColorzone]=Colorzones[TERRITORY_DATA[terr].getColorzone()].append(TERRITORY_DATA[terr])

#%%Map gen

#map generation + troop placement
def drawMap():
    """
    Parameters
    ----------
    None

    Returns
    -------
    None
    """
    players = set()
    for player in TERRITORY_DATA:
        if TERRITORY_DATA[player].getOwner() != None:
            players.add(TERRITORY_DATA[player].getOwner())
    for player in players:
        plt.plot([],[],player.getColor(),marker = "o",linestyle = "",label = player.getName() if len(player.getName())<=7 else player.getName()[0:4]+"...")
    if len(players) != 0:
        plt.legend(ncol = len(players), loc = "upper right",fontsize = 7, columnspacing = 1 )
    placed_pieces={} 
    for capt_terr in TERRITORY_DATA:
        placed_pieces[capt_terr]={}
        if TERRITORY_DATA[capt_terr].getOwner()!=None:
            placed_pieces[capt_terr]["cannon"]=(TERRITORY_DATA[capt_terr].getPos()[0],TERRITORY_DATA[capt_terr].getPos()[1],TERRITORY_DATA[capt_terr].getOwner().getColor(),TERRITORY_DATA[capt_terr].getTroopcount()//10)
            placed_pieces[capt_terr]["horse"]=(TERRITORY_DATA[capt_terr].getPos()[0],TERRITORY_DATA[capt_terr].getPos()[1],TERRITORY_DATA[capt_terr].getOwner().getColor(),(TERRITORY_DATA[capt_terr].getTroopcount()-placed_pieces[capt_terr]["cannon"][3]*10)//5)
            placed_pieces[capt_terr]["infantry"]=(TERRITORY_DATA[capt_terr].getPos()[0],TERRITORY_DATA[capt_terr].getPos()[1],TERRITORY_DATA[capt_terr].getOwner().getColor(),TERRITORY_DATA[capt_terr].getTroopcount()-placed_pieces[capt_terr]["cannon"][3]*10-placed_pieces[capt_terr]["horse"][3]*5)
        else:
            placed_pieces[capt_terr]["cannon"]=(TERRITORY_DATA[capt_terr].getPos()[0],TERRITORY_DATA[capt_terr].getPos()[1],None,TERRITORY_DATA[capt_terr].getTroopcount()//10)
            placed_pieces[capt_terr]["horse"]=(TERRITORY_DATA[capt_terr].getPos()[0],TERRITORY_DATA[capt_terr].getPos()[1],None,(TERRITORY_DATA[capt_terr].getTroopcount()-placed_pieces[capt_terr]["cannon"][3]*10)//5)
            placed_pieces[capt_terr]["infantry"]=(TERRITORY_DATA[capt_terr].getPos()[0],TERRITORY_DATA[capt_terr].getPos()[1],None,TERRITORY_DATA[capt_terr].getTroopcount()-placed_pieces[capt_terr]["cannon"][3]*10-placed_pieces[capt_terr]["horse"][3]*5)
    img = plt.imread('map.jpeg')
    plt.margins(x=0,y=0)
    plt.imshow(img)
    
    plt.plot(155,110,"w",marker= r"$\text{1. CROSS}$", ms=24, mew = 0.1, alpha = 0.5)
    plt.plot(155,130,"w",marker= r"$\text{CANCER}$", ms=22, mew = 0.1,alpha = 0.5)
    plt.plot(155,150,"w",marker= r"$\text{INSTITUTE}$", ms=25,mew = 0.1,alpha = 0.5)
    plt.plot(288,75,"w",marker= r"$\text{2. SOUTH}$", ms=23,mew = 0.1,alpha = 0.5)
    plt.plot(288,95,"w",marker= r"$\text{FIELD}$", ms=15,mew = 0.1,alpha = 0.5)
    plt.plot(485,110,"w",marker= r"$\text{3. LISTER}$", ms=25,mew = 0.1,alpha = 0.5)
    plt.plot(485,130,"w",marker= r"$\text{CENTRE}$", ms=21,mew = 0.1,alpha = 0.5)
    plt.plot(435,300,"w",marker= r"$\text{4. JUBILEE}$", ms=24,mew = 0.1,alpha = 0.5)
    plt.plot(435,320,"w",marker= r"$\text{AUDITORIUM}$", ms=30,mew = 0.1,alpha = 0.5)
    plt.plot(385,427.5,"w",marker= r"$\text{5. ECHA}$", ms=22,mew = 0.1,alpha = 0.5)
    plt.plot(290,240,"w",marker= r"$\text{6. HEATING}$", ms=30,mew = 0.1,alpha = 0.5)
    plt.plot(290,260,"w",marker= r"$\text{PLANT}$", ms=17,mew = 0.1,alpha = 0.5)
    
    plt.plot(110,550,"w",marker= r"$\text{7. CORBETT}$", ms=28,mew = 0.2,alpha = 0.5)
    plt.plot(110,570,"w",marker= r"$\text{HALL}$", ms=13,mew = 0.2,alpha = 0.5)
    plt.plot(222,550,"w",marker= r"$\text{8. CBS}$", ms=16,mew = 0.2,alpha = 0.5)
    plt.plot(410,555,"w",marker= r"$\text{9. U ALBERTA}$", ms=36,mew = 0.2,alpha = 0.5)
    plt.plot(411,579,"w",marker= r"$\text{HOSPITAL}$", ms=27,mew = 0.2,alpha = 0.5)
    plt.plot(566,550,"w",marker= r"$\text{10. KATZ}$", ms=16,mew = 0.2,alpha = 0.5)
    plt.plot(245,715,"w",marker= r"$\text{11. CPPB}$", ms=22,mew = 0.2,alpha = 0.5)
    plt.plot(386.5,705,"w",marker= r"$\text{12.}$", ms=6,mew = 0.1,alpha = 0.7)
    plt.plot(386.5,725,"w",marker= r"$\text{GARNEAU}$", ms=18,mew = 0.1,alpha = 0.7)
    plt.plot(520,705,"w",marker= r"$\text{13. NEWTON}$", ms=27,mew = 0.2,alpha = 0.5)
    plt.plot(520,725,"w",marker= r"$\text{PLACE}$", ms=15,mew = 0.2,alpha = 0.5)
    
    plt.plot(710,153,"w",marker= r"$\text{14. VARSITY}$", ms=26,mew = 0.2,alpha = 0.5)
    plt.plot(710,173,"w",marker= r"$\text{COMMONS}$", ms=24,mew = 0.2,alpha = 0.5)
    plt.plot(710,340,"w",marker= r"$\text{15. VVC}$", ms=22,mew = 0.2,alpha = 0.5)
    plt.plot(710,550,"w",marker= r"$\text{16. EDUCATION}$", ms=32,mew = 0.2,alpha = 0.5)
    plt.plot(710,568,"w",marker= r"$\text{CENTRE}$", ms=17,mew = 0.2,alpha = 0.5)
    plt.plot(672,710,"w",marker= r"$\text{17. TEL}$", ms=16,mew = 0.2,alpha = 0.7)
    plt.plot(748,710,"w",marker= r"$\text{18. FAB}$", ms=17,mew = 0.2,alpha = 0.5)
    plt.plot(900,625,"w",marker= r"$\text{19. HUB}$", ms=21,mew = 0.2,alpha = 0.5)
    plt.plot(900,553,"w",marker= r"$\text{20. RUTHERFORD}$", ms=38,mew = 0.2,alpha = 0.5)
    plt.plot(915,440,"w",marker= r"$\text{21. QUAD/}$", ms=23,mew = 0.2,alpha = 0.5)
    plt.plot(915,459,"w",marker= r"$\text{CAB}$", ms=10,mew = 0.2,alpha = 0.5)
    plt.plot(855,338,"w",marker= r"$\text{22. SUB}$", ms=22,mew = 0.2,alpha = 0.5)
    plt.plot(852,200,"w",marker= r"$\text{23. NREF}$", ms=24,mew = 0.2,alpha = 0.5)
    plt.plot(975,250,"w",marker= r"$\text{24. ETLC}$", ms=24,mew = 0.2,alpha = 0.5)
    plt.plot(1130,220,"w",marker= r"$\text{25. NINT}$", ms=26,mew = 0.2,alpha = 0.5)
    plt.plot(1070,430,"w",marker= r"$\text{26. CCIS}$", ms=26,mew = 0.2,alpha = 0.5)
    plt.plot(1200,530,"w",marker= r"$\text{27. FOREST}$", ms=29,mew = 0.2,alpha = 0.5)
    plt.plot(1200,555,"w",marker= r"$\text{RESERVE}$", ms=24,mew = 0.2,alpha = 0.5)
    
    plt.xticks([])
    plt.yticks([])
    for i in placed_pieces:
        for piece in placed_pieces[i]:
            x = placed_pieces[i][piece][0]
            y = placed_pieces[i][piece][1]
            color = placed_pieces[i][piece][2]
            count = placed_pieces[i][piece][3]
            if piece == "infantry" and count != 0:
                if i == 17 or i == 18:
                    x = x + 20
                    y = y + 10
                infantry(x, y, color, count)
            elif piece == "horse" and count != 0:
                if i == 17 or i == 18:
                    x = x - 30
                    y = y + 65
                if i == 10:
                    x = x - 45
                    y = y + 60
                if i == 8:
                    x = x - 43
                    y = y + 55
                if i == 5:
                    x = x - 60
                    y = y + 35
                horse(x, y, color, count)
            elif piece == "cannon" and count != 0:
                if i == 26:
                    x = x - 15
                if i == 22:
                    y = y - 30
                if i == 21:
                    y = y - 28
                if i == 19:
                    y = y - 45
                if i == 20:
                    x = x - 95 
                    y = y - 90
                if i == 17 or i == 18:
                    x = x - 20
                if i == 14:
                    y = y - 28
                if i == 10:
                    x = x - 35
                if i == 11 or i == 12 or i == 13:
                    y = y - 20
                    x = x - 10
                if i == 8 or i == 9:
                    x = x - 15
                    y = y - 10
                if i == 7:
                    y = y - 15
                if i == 5:
                    x = x + 115
                    y = y - 58
                if i == 2:
                    y = y - 17
                cannon(x, y, color, count)
    plt.show()
    return()

# Designing troops and defining functions to append a specific troop on the map
def infantry(x,y,color,count):
    infantry_des = [
        (-0.2, 1.0), (0.2, 1.0), (0.25, 0.8), (0.15, 0.7),   
        (0.5, 0.7), (0.9, 0.9), (0.9, 0.85), (0.5, 0.55),    
        (0.25, 0.5), (0.3, -0.5), (0.1, -1.0), (-0.05, -1.0), 
        (0.0, -0.3), (-0.15, -1.0), (-0.3, -1.0),            
        (-0.3, 0.5), (-0.2, 0.7), (-0.25, 0.8),              
    ]
    plt.plot(x-40, y-50, color , marker = infantry_des, ms = 9, mew = 0.005, zorder = 3)
    plt.plot(x-20, y-50, color, marker= f"$x{count}$",ms = 7, zorder=3, mew= 0.5)
    
def horse(x,y,color,count):
    horse_des = [
        (0.95, 0.35), (0.88, 0.52), (0.78, 0.62), (0.76, 0.90), (0.68, 0.74),
        (0.55, 0.68), (0.40, 0.55), (0.25, 0.45), (0.00, 0.40), (-0.35, 0.40),
        (-0.55, 0.36), (-0.64, 0.25), (-0.80, 0.22), (-0.96, -0.05), (-0.98, -0.40),
        (-0.88, -0.40), (-0.84, -0.08), (-0.66, 0.06), (-0.64, -0.40), (-0.70, -0.98),
        (-0.56, -0.98), (-0.48, -0.50), (-0.40, -0.28), (-0.34, -0.50), (-0.36, -0.98),
        (-0.22, -0.98), (-0.18, -0.50), (-0.12, -0.22), (0.05, -0.20), (0.15, -0.22),
        (0.20, -0.50), (0.18, -0.98), (0.32, -0.98), (0.36, -0.50), (0.42, -0.25),
        (0.46, -0.50), (0.50, -0.98), (0.64, -0.98), (0.58, -0.45), (0.55, -0.10),
        (0.62, 0.10), (0.70, 0.30), (0.80, 0.30), (0.92, 0.24),
    ]
    plt.plot(x+15,y-50,color,marker = horse_des, ms=9, mew= 0.005, zorder = 3)
    plt.plot(x+45 , y-50, color, marker= f"$x{count}$",ms = 7, zorder=3, mew = 0.5)

def cannon(x,y,color,count):
    cannon_des = [
        (-0.45, -0.21), (0.50, 0.10), (0.57, 0.04), (0.69, 0.08),
        (0.61, 0.35), (0.50, 0.31), (0.47, 0.23), (-0.51, 0.02), (0.38, -0.40), (0.36, -0.28), (0.31, -0.18), (0.22, -0.09), (0.12, -0.04),
        (0.00, -0.02), (-0.12, -0.04), (-0.22, -0.09), (-0.31, -0.18), (-0.36, -0.28),
        (-0.38, -0.40), (-0.36, -0.52), (-0.31, -0.62), (-0.22, -0.71), (-0.12, -0.76),
        (0.00, -0.78), (0.12, -0.76), (0.22, -0.71), (0.31, -0.62), (0.36, -0.52)
    ]
    plt.plot(x, y+40, color,marker = cannon_des, ms = 9, zorder = 3)
    plt.plot(x+35 , y+40, color, marker= f"$x{count}$",ms = 7, zorder=3, mew = 0.5)


#%%main
def main():
    drawMap()
    
    print("-"*109)
    print(" "*47 +"\033[31mRISK UoALBERTA\033[0m")
    print("-"*109)
    print("1. How to play")
    print("2. Start game")

    action=validInput((1,2),"PLEASE SELCT AN ACTION(1 OR 2): ", "Please enter an integer 1 or 2 ")

    if action == 1:
        tutorial()
    else:
        print("LETS START: CONQUER THE UoAlberta!")
    
    #player input on number of players
    No_players=validInput((2,6),"How many payers are playing(2-6 allowed)?\n","Invalid number of players, please enter again ")
    
    players=playerInitialise(No_players)
    players=initialdiceroll(players)
    
    #Placing one terittory in each spot and continuing to place troops until all troops are gone
    place_troops(players,True)
    
    #main game loop
    activeplayers=players.copy()
    while len(activeplayers)>1:
        for player in activeplayers.copy():
            added=False
            while True:
                print(f"{player.getName()}'s turn")
                if player.army.getTroopcount("*")==0:
                    print(f"{player.getName()} is eliminated!")
                    activeplayers.remove(player)
                    break
                if not added:
                    player.army.addTroop("undefined", len(player.getTerritories())//3)    
                    print(f"{len(player.getTerritories())//3} troops awarded to {player.getName()} for owning {len(player.getTerritories())} territories.")
                    for color in ["Red","Blue","Green"]:
                        if all(terr in player.getTerritories() for terr in Colorzones[color]):
                            print(f"{Colorzones['rewards'][color]} troops awarded to {player.getName()} for owning all the {color} territories.")
                            player.army.addTroop("undefined", Colorzones['rewards'][color])
                    place_troops([player])
                    added=True
                print("Choices:")
                print("1)Attack")
                print("2)Move")
                print("3)Pass")
                choice=validInput((1,3),"What do you want to do?(Enter number corresponding to choice) ", "Invalid choice. Please choose again. ")
                if choice==1:
                    print("You may enter 0 at any time to return to this choice menu if you decide to chnage your mind")
                    Attack(player)
                    drawMap()
                    continue
                elif choice==2:
                    print("You may enter 0 at any time to return to this choice menu if you decide to chnage your mind")
                    Movetroops(player)
                    continue
                else:    
                    break #pass option
    
    print("Game Over")
    print(f"WINNER is {activeplayers[0].getName()}")
      
if __name__=="__main__":
    main()
    
