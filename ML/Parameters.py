import numpy as np
# You can PLAY with the parameters at the bottom of this file
SEED = 42 # Random seed for reproducibility

# Nodes per element (Triangles first order)
nod_e = 3

# Type of element according ParaView (Triangles first order)
typeE_Paraview = 5

# Gaussian points
shi = np.array([1.0 / 3.0])
eta = np.array([1.0 / 3.0])
w = np.array([1.0])

# Total area of domain
area = 27.161328 # This is the area (m^2) of the telescope mirror :D

# --------------------------------
# --------------------------------
# You can PLAY with this parameters!

# Input points (Initial observations)
p_input = 1 # Number of random points in the domain 

# theta --> [var,l,noise_std]
# var: variance of the data 
# l: Length Scale of the kernels (has to do with the dimensions of the square!)
# noise_std: The noise we add when we compute the GP posterior

mean_prior = 48.0 # Mean of the prior in the first iteration

# These are the hyperparameters for several experiments

theta_experiments = np.array([[36.0,5.0,5e-3],
                              [36.0,9.0,5e-3],
                             [36.0,14.0,5e-3],
                             [36.0,19.0,5e-3],
                             [36.0,24.0,5e-3]])

# Kernel: You can choose these names
         # rbf
         # linear
         # white
         # periodic
         # matern32
         # matern52
KernelName = "rbf"

# Convergence criteria
# The loop in Main is going to stop when std_yref (see Main) reaches this value
# std_yref: standard deviation of the reference output (mean temperature)
tolerance =  0.002 #0.02

