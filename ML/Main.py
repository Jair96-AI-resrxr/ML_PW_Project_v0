"""
See the file run.sh to run this code
"""
import numpy as np
import random
from Parameters import theta_experiments,KernelName,tolerance,SEED
from LoadData import nodes,yrefFEM
from InitialObservations import InitialData
from GPPosterior import MyGP_pos
from VTKFile import WriteVTK
from BayesianCuadrature import PosteriorAvg
from AcquisitionFunction import Acquisition
from Write import WriteData
from NodalError import LargestError

n_exp = len(theta_experiments) # Number of experiments
with open("Gnuplot/theta.dat", 'w') as file:
    file.write('%d' % n_exp)
    file.write("\n")

for j in range(n_exp):
    print(" ")
    print("Experiment: ",j+1,"/",n_exp)
    theta = theta_experiments[j]
    random.seed(SEED)
    x_star,y_star,x,y,obs = InitialData()
    # p_input: Number of initial observations
    # x: Initial observations (x,y)
    # y: Output of the initial observations (T)
    # x_star: Complete input space (x,y)
    # y_star: Complete output space (T)
    # obs: Indices of initial observations

    x_star = np.vstack((x_star))
    x = np.vstack((x))
    print("Initial set of inputs")
    print(x)

    error_yref = []
    rmse_nodal = []
    std_yref_all = []
    p_all = []
    worstx_all = []
    worsty_all = []

    # Initialise the standard deviation of the reference output
    std_yref = 1.0

    i = 0
    while((std_yref > tolerance) and (len(obs)<=30)):
        i += 1        
        # Compute the posterior and the x-coord minima of each sample
        mu,var = MyGP_pos(KernelName,x,y,x_star,theta)

        VTKfilename = f"Results/Experiment{j}_GP{i}.vtk"

        # Write the posterior in a VTK file
        WriteVTK(x_star,mu,VTKfilename,obs)

        # Calculate the best set of nodes and the worst one
        p,worstx,worsty = LargestError(x_star,y_star,mu)
        p_all.append(p) # Percentaje of best nodes from mu
        worstx_all.append(worstx) # Location of the worst estimation from mu
        worsty_all.append(worsty) # Value of the worst estimation from mu

        # Compute the RMSE
        rmse = 0.0
        for k in range(nodes):
            rmse += (mu[k]-y_star[k])**2
        rmse = np.sqrt(rmse/nodes)
        rmse_nodal.append(rmse)

        # Compute the posterior mean and variance of the integral of the output
        mu_yref,var_yref,b = PosteriorAvg(mu,var)

        # Posterior Standard deviation of the integral of the output
        std_yref = np.sqrt(var_yref)
        std_yref_all.append(std_yref)

        # Compute index with the largest expected reduction in the posterior var. of the reference output
        next_index = Acquisition(b,var,obs)
        obs = np.append(obs,next_index)

        print(f"\r Number of Observations: {len(obs)}    Convergence: {std_yref - tolerance:.4f}", end="")

        # Add the next value to the initial observations
        x = np.vstack((x,x_star[next_index]))
        y = np.append(y,y_star[next_index])

        # Quantify confidence in the estimated average
        std_yref = np.sqrt(var_yref)
        lower = mu_yref - 1.96 * std_yref
        upper = mu_yref + 1.96 * std_yref
        #print(f"Average temperature: {mu_yref:.4f}")
        #print(f"95% credible interval: [{lower:.4f}, {upper:.4f}]")

        # Compute the absolute error of the reference output (Simple Regret)
        error_yref.append(abs(mu_yref - yrefFEM))

    # Export some reulsts in data files
    WriteData(theta,error_yref,rmse_nodal,std_yref_all,p_all,worstx_all,worsty_all,j)