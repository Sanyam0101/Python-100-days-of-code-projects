class entity:
    def _init_(self):
        self.stuff = 0
    def add(self, object):
        prev = self.stuff 
        try :      
            w = object.stuff 
            object.stuff -= 1
        except Exception:
            w = object
        
        self.stuff = w + prev        
        
        print("entity got the stuff")

you = entity()
youpast= entity()
# you are given a wooden board
you.add(1) # present
youpast.add(1) # past
# you time travel to your past you with one board
youpast.add(you)
# how much boards are you left with
print(you.stuff)