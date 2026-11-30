from Parameters import Q_gen,xs,ys,sigma
import numpy as np

def HeatSource(x,y):
    Q =  Q_gen[0]*np.exp(-((x-xs[0])**2.0 + (y-ys[0])**2.0)/(2.0*sigma**2.0))
    Q += Q_gen[1]*np.exp(-((x-xs[1])**2.0 + (y-ys[1])**2.0)/(2.0*sigma**2.0))
    return Q