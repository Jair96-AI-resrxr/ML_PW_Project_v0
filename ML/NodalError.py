import numpy as np
from LoadData import nodes

def LargestError(x_star,y_star,y):
    # x_star: Complete input space (x,y)
    # y_star: Complete output space (T)
    # y: Output of the GP

    bestNodes = 0 # Number of nodes within ±1
    worstNodeVal = 0.0 # Error of the worst estimation
    worstNodeLoc = [] # Location (x,y) of the worst estimation
    for i in range(nodes):
        # Compute the absolute error
        AbsError = np.abs(y[i]-y_star[i])

        # Count the best nodes
        if(AbsError <= 1):
            bestNodes += 1

        # Save the value and location of the worst estimation
        if(AbsError > worstNodeVal):
            worstNodeVal = AbsError
            worstNodeLoc = [x_star[i]]

    # Percentaje of best nodes
    x = bestNodes*100/nodes
    return x,worstNodeLoc,worstNodeVal


        



