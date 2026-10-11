import numpy as np

class territory():
    def __init__(self,name,owner):
        self.__name=name
        self.__owner=owner
    def changeOwner(self,newowner):
        self.__owner=newowner
    def getTroopcount(self):
        if self.__owner!=None:
            return self.__owner.army.getTroopcount[self]
        

class army():
    def __init__(self,troopcount):
        self.__troops={"undefined":troopcount}
        self.__troopcount=troopcount
    def addTroop(self,territory,count):
        self.__troops[territory]+=count
    def delTroop(self,territory,count):
        self.__troops[territory]-=count
    def moveTroop(self,initialterritory,finalterritory,count):
        self.__troops[initialterritory]-=count
        self.__troops[finalterritory]+=count
    def getTroopcount(self,territory):
        if territory=="*":
            return self.__troopcount
        else:
            return self.__troops[territory]

class player():
    def __init__(self,name,color,troopcount):
        self.__name=name
        self.__color=color
        self.army=army(troopcount)
        self.__territory=[]
    def getName(self):
        return self.__name
    def getColor(self):
        return self.__color
    def addTerrirory(self,territory):
        self.__territory.append(territory)
    def delTerrirory(self,territory):
        self.__territory.remove(territory)
        
def rollDice(count,descending=True):
    rolls=np.random.randint(1,7,count)
    if descending:
        return np.sort(rolls,descending=True)
    else:
        return np.sort(rolls)
        
    
