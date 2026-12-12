class data:
    def __init__(self):
      self.d = {}
      self.waiting = {}

    def add(self, s,  values):
      self.d[s] =  values

    def getd(self):
      return self.d

    def wait(self, on, value):
      if self.waiting.get(on, None):
        self.waiting[on].add(value)
      else:
        self.waiting[on]= set()
        self.waiting[on].add(value)
      

dataset = data()

def mapTo(l: list[str]):   
  while len(l) > 0:
    s = l.pop(0)  
    tokens = s.split(' ')
   # print(tokens)
    if(tokens[2] == 'at'):
      dataset.add(tokens[0], list(map(int,tokens[3].split(','))))
      if tokens[0] in dataset.waiting:
        l.extend(dataset.waiting[tokens[0]])
        del dataset.waiting[tokens[0]]
    elif (tokens[2] == 'between'):         
      p1, p2 = (dataset.getd().get(tokens[3],None), dataset.getd().get(tokens[5],None))
      if (p1 and p2):
        x1,y1 = p1
        x2,y2 = p2
        dataset.add(tokens[0], [(x1+x2)//2, (y1+y2)//2]) 
        if tokens[0] in dataset.waiting:
          l.extend(dataset.waiting[tokens[0]])
          del dataset.waiting[tokens[0]]
      else:
        p_= dataset.getd().get(tokens[0],None)
        if p_:
          ex, mis = (3,5) if p1 else (None, None)          
          ex, mis = (5,3) if p2 and not p1 else (ex, mis)
          p_x, p_y = p_
          if ex:
            n_x=p_x*2 - (p1[0] if ex == 3 else p2[0])
            n_y= p_y*2 - (p1[1] if ex == 3 else p2[1])
            dataset.add(tokens[mis], [n_x, n_y] )            
            if tokens[mis] in dataset.waiting:
              l.extend(dataset.waiting[tokens[mis]])
              del dataset.waiting[tokens[mis]] 
            if tokens[ex] in dataset.waiting:
              l.extend(dataset.waiting[tokens[ex]])
              del dataset.waiting[tokens[ex]]  
        else: 
          dataset.wait(tokens[0],s) 
        # try getting from dictionary again after above operations           
        if dataset.getd().get(tokens[3], None) == None:
          dataset.wait(tokens[3],s)          
        if dataset.getd().get(tokens[5], None) == None:
          dataset.wait(tokens[5],s)            
    elif (tokens[-2] == 'from'):
     distance= tokens[2] 
     p=tokens[-1]     
     coords = dataset.getd().get(p, None)     
     dest = tokens[0]
     if not coords and dataset.getd().get(tokens[0], None):
         coords = dataset.getd().get(tokens[0])
         dest = p
         p = tokens[0]         
     if coords:
        x,y = coords
        xd,yd = distance.split(',')
        original = p==tokens[-1]
        if xd.startswith('+') :
          if original:
            x = x + int(xd[1:])
          else:
            x = x - int(xd[1:])
        elif xd.startswith('-'):
          if original:
            x = x - int(xd[1:])
          else:
            x = x + int(xd[1:])
        else:
          if original:
            x = x + xd
          else:
            x = x- xd
        if yd.startswith('+'):
            if original:
              y = y + int(yd[1:])
            else:
              y = y - int(yd[1:])
        elif yd.startswith('-'):
            if original:
              y = y - int(yd[1:])
            else: 
              y = y + int(yd[1:])
        else:
            if original:
              y = y + yd
            else:
             y = y - yd        
        dataset.add(dest, [x,y])
        if dest in dataset.waiting:
          l.extend(dataset.waiting[dest])
          del dataset.waiting[dest]
        if p in dataset.waiting:
          l.extend(dataset.waiting[p])
          del dataset.waiting[p]
     else:
        dataset.wait(dest,s) 
        dataset.wait(p,s)
    else:
      pass

 
    

# l = ["A is at 10606,13707",
#     "B is +17,-161 from A",
#     "C is -91,+60 from D",
#     "E is at 10379,13888",
#     "G is +0,-0 from H",
#     "SHOVEL is between F and C",
#     "F is at 9960,13817",
#     "D is between E and B",]

with open('7.txt') as f:
   content = f.read()   
   l = content.split('\n')

mapTo(l)
r = []
for k in dataset.waiting:  
  r.extend(list(dataset.waiting.get(k)))
mapTo(r)
#print(dataset.getd())
print(dataset.getd().get('SHOVEL'))
print(dataset.getd().get('X'))
print(dataset.waiting.get('X'))
print(dataset.getd().get('SKRCFK'))


