import numpy as np
from Parameters import p_input,KernelName

def WriteData(theta,error,rmse,std,p,wx,wy,i_exp):
    # theta: Hyperparameters of the experiment
    # error: Absolute error of the mean temperature in every iteration
    # std: Posterior standard deviation of the mean temperature
    # p: percentaje of the best outputs 
    # wx: Location of the worst output
    # wy: Value of the worst output
    # i_exp: Index of the experiment

    it = len(error) # Number of iterations to convergence
    wx = np.vstack((wx))

    # Write the hyperparameters of each experiment
    with open("Gnuplot/theta.dat", 'a') as file:
        file.write(f"{theta[0]:15.8f}")
        file.write(f"{theta[1]:15.8f}")
        file.write(f"{theta[2]:15.8f}\n")

    # Write the absolute error of the temperature mean and the RMSE of nodal temperature  
    with open("Results/error{}.dat".format(i_exp+1), 'w') as file:
        for i in range(it):
            file.write(f"{p_input+i:15.8f}")
            file.write(f"{ error[i]:15.8f}")
            file.write(f"{   std[i]:15.8f}")
            file.write(f"{  rmse[i]:15.8f}\n")

    # Write the std of the temperature mean   
    with open("Results/std_{}{}.dat".format(KernelName,i_exp+1), 'w') as file:
        for i in range(it):
            file.write(f"{p_input+i:15.8f}")
            file.write(f"{ error[i]:15.8f}")
            file.write(f"{  std[i]:15.8f}\n")

    # Write statistics of best and worst data
    with open("Results/best_worst{}.dat".format(i_exp+1), 'w') as file:
        for i in range(it):
            file.write(f"{p_input+i:15.8f}")
            file.write(f"{p[i]:15.8f}")
            file.write(f"{wx[i][0]:15.8f}")
            file.write(f"{wx[i][1]:15.8f}")
            file.write(f"{wy[i]:15.8f}\n")



