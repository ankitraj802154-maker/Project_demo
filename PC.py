# PC.py
def fac(x):
    if x==1:
        return 1
    return x*fac(x-1)

def perm(x,y):
      if x-y==0 or x-y==1:
           return x*fac(x-1)      
      elif x-y==x:
           return 1        
      elif x==0 or y>x:
           print("not defined")        
      else:
           return (x*fac(x-1))//((x-y)*fac((x-y)-1))      
  
def comb(x,y):
      if x-y==1:
           return x
      elif x-y==0:
           return 1
      elif y==0:
           return 1
      elif x==0 or y>x:
           print("not defined")
      else:
           return (x*fac(x-1))//((y*fac(y-1))*((x-y)*fac((x-y)-1)))
      



