def WriteData(x,obs,error):
    # x: Coordinates of the observations (x,y)
    # obs: Indices of the observations
    # error: Absolute error of the mean temperature in every iteration

    n_obs = len(obs) # Number of observations
    it = len(error) # Number of iterations to convergence

    # Write the observations of the whole run
    with open("Results/observations.dat", 'w') as file:
        for i in range(n_obs):
            file.write(f"{x[obs[i]][0]:15.8f}")
            file.write(f"{x[obs[i]][1]:15.8f}\n")

    # Write the absolute error   
    with open("Results/error.dat", 'w') as file:
        for i in range(it):
            file.write(f"{error[i]:15.8f}\n")
         
    
            
