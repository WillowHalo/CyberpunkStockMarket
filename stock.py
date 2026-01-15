import random as r
from random import randrange, random
import re
import matplotlib.pyplot as plt

class Market():
    def __init__(self):
        self.start = randrange(0, 25) + random()
        self.a = random()+random()-1
        self.x = [0]
        self.y = [self.start]
        self.a_hist = [self.a*self.y[0]+self.y[0]]
        self.ori = [self.y[0]]
        self.zer = [0]
        # vars of: min, max, weight for each point's variance
        self.pvar = [97, 104, 4]
        # vars of old, new, special acceleration weights
        self.avar = [5, 2, 6]
        self.add_point()
        self.graph = plt.plot(self.x, self.y)[0]
        # pretty up the graph
        plt.axis("off")
        plt.subplots_adjust(top=1, bottom=-0.045, left=-0.045, right=1.045)

    def add_point(self):
        bot, top, w = tuple(self.pvar) 
        m = randrange(bot+round(self.a*w), top+round(self.a*w))/100
        self.x.append(self.x[-1]+1)
        self.y.append(self.y[-1]*m)
        self.a_hist.append(self.a*self.y[0]+self.y[0])
        self.ori.append(self.y[0])
        self.zer.append(0)

    def run(self, n, leng):
        old, new, s = tuple(self.avar)
        for i in range(int(leng/n)):
            for i in range(n):
                self.step()
            self.a = (old*self.a)
            self.a += (random()-0.5)*new*2
            self.a /= new+old
        # actions to do at end of runs
        self.a = (old*self.a)
        self.a += (random()-0.5)*s*2
        self.a /= old+s
        return self.diff()

    def step(self): # add one point
        self.add_point()
        self.update_graph()
    
    def update_graph(self):
        self.graph.remove()
        self.graph = plt.plot(self.x, self.y, color=[.9, .4, .7])[0]
        plt.plot(self.x, self.zer, color=[0, 0, 0])
        plt.plot(self.x, self.a_hist, color=[.7, .9, .4])
        plt.plot(self.x, self.ori, color=[.4, .7, .9])
        plt.pause(0.0005)

    def hide(self):
        self.graph.remove()
        plt.plot(self.x, self.a_hist, color=[.1, .6, .3])
    
    def diff(self):
        d = self.y[-1] - self.y[0]
        diff = d/self.y[0]
        return (r(diff+1))

def r(val): # only gives top 3 digits
    mag = re.search("[0-9]+", str(val)).group()
    if mag != "0":
        val = val / (10** (len(mag)-1) )
        val = round(val, 2) * (10 ** (len(mag)-1) )
    val = round(val, 3)
    if len(mag) >=3:
        val = int(val)
    return val

def product(lis):
    out = 1
    for i in lis:
        out *= i
    return out
def avg(var):
    return sum(var)/len(var)

vals = []
def reseting_type():
    while len(vals)<100:
        s = Market()
        s.add_point()
        vals.append(s.run(10, 150))
        plt.cla()
        d = product(vals)
        print(d, avg(vals), vals[-1], "", sep="\n")


#reseting_type()

