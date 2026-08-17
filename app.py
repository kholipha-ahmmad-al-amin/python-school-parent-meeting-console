from dataclasses import dataclass
@dataclass
class Item: id:str; owner:str; status:str="OPEN"; score:int=1
class Console:
 def __init__(self,capacity=100): self.capacity=capacity;self.items={}
 def create(self,id,owner,score=1):
  if not id or not owner or score<1 or id in self.items or len(self.items)>=self.capacity:return False
  self.items[id]=Item(id,owner,"OPEN",score);return True
 def close(self,id):
  x=self.items.get(id)
  if not x or x.status!="OPEN":return False
  x.status="CLOSED";return True
 def reopen(self,id):
  x=self.items.get(id)
  if not x or x.status!="CLOSED":return False
  x.status="OPEN";return True
