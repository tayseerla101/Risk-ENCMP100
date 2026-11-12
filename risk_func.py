import numpy as np

class territory():
    def __init__(self,name,colorzone,pos,neighbour,owner=None):
        self.__name=name
        self.__owner=owner
        self.__pos=pos
        self.__colorzone=colorzone
        self.__neighbour=neighbour
    def getOwner(self):
        return self.__owner
    def changeOwner(self,newowner):
        self.__owner=newowner
    def getNeighbour(self):
        return self.__neighbour
    def getTroopcount(self):
        if self.__owner!=None:
            return self.__owner.army.getTroopcount[self]
        else:
            return 0
    def getPos(self):
        return self.__pos
    def DEBUG(self):
        return (self.__name,
        self.__owner,
        self.__pos,
        self.__colorzone)
        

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
    def DEBUG(self):
        return (
            self.__troops,
            self.__troopcount
        )
        

class Player():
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
        territory.changeOwner(self)
    def delTerrirory(self,territory):
        self.__territory.remove(territory)
        territory.changeOwner(None)
    def DEBUG(self):
        return(self.__name,
        self.__color,
        self.army,
        self.__territory)
        
def rollDice(count,descending=True):
    rolls=np.random.randint(1,7,count)
    if descending:
        return np.sort(rolls,descending=True)
    else:
        return np.sort(rolls)
    
def validInput(values,msg,errormsg,rangebool=False,incluisive=True):
    """
    values should be a string. If string, the input value cannot equal it.
        or list/tuple of the structure(lower,Upper)
    msg is the input message
    errormsg is the error message
    if rangebool is True, ,this allows for all real values to be allowed, not just integers. If False, it will only allow integers.
    inclusive = whether or no the boundary limits shpuld be included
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
        
    
