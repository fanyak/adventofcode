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
        self.waiting[on].append(value)
      else:
        self.waiting[on]=[value]
      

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
          ex, mis = (5,3) if p2 and not ex else (ex, mis)
          p_x, p_y = p_
          if ex:
            n_x=p_x*2 - (p1[0] if ex == 3 else p2[0])
            n_y= p_y*2 - (p1[1] if ex == 3 else p2[1])
            dataset.add(tokens[mis], [n_x, n_y] )            
            if tokens[mis] in dataset.waiting:
              l.extend(dataset.waiting[tokens[mis]])
              del dataset.waiting[tokens[mis]]   
        # try getting from dictionary again after above operations           
        if not dataset.getd().get(tokens[3],None):
          dataset.wait(tokens[3],s)          
        if not dataset.getd().get(tokens[5],None):
          dataset.wait(tokens[5],s)            
    elif (tokens[-2] == 'from'):
     distance= tokens[2] 
     p=tokens[-1]
     pd = dataset.getd().get(p, None)
     src = pd if pd else dataset.getd().get(tokens[0], None)
     dest =  tokens[0] if pd else p
     if src:
        x,y = src
        xd,yd = distance.split(',')
        if xd.startswith('+') :
          if pd:
            x = x + int(xd[1:])
          else:
            x = x - int(xd[1:])
        elif xd.startswith('-'):
          if pd:
            x = x - int(xd[1:])
          else:
            x = x + int(xd[1:])
        else:
          if pd:
            x = x + xd
          else:
            x = x- xd
        if yd.startswith('+'):
            if pd:
              y = y + int(yd[1:])
            else:
              y = y - int(yd[1:])
        elif yd.startswith('-'):
            if pd:
              y = y - int(yd[1:])
            else: 
              y = y + int(yd[1:])
        else:
            if pd:
              y = y + yd
            else:
             y = y - yd

        dataset.add(dest, [x,y])
        if dest in dataset.waiting:
          l.extend(dataset.waiting[dest])
          del dataset.waiting[dest]
     else:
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
#print(dataset.getd())
print(dataset.getd().get('SHOVEL'))
print(dataset.getd().get('X'))

# def b(s):
#   d=dataset.getd()
#   q = [s]
#   (type, values) = d.get(s[0])
#   if(type == 'known'):
#     return value
#   if(type =='between'):
#     p1, p2= b(values[0]), b(values[1])
#     q.append(p1)
#     q.append(p2)
