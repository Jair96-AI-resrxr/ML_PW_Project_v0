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
p_input = 2 # Number of random points in the domain 

# theta --> [var,l,noise_std]
# var: variance of the data 
# l: Length Scale of the kernels (has to do with the dimensions of the square!)
# noise_std: The noise we add when we compute the GP posterior

# These are the hyperparameters for several experiments
theta_experiments = np.array([[1.0,1.0,5e-3],
                             [1.0,1.5,5e-3],
                             [1.0,2.0,5e-3],
                             [1.0,2.5,5e-3],
                             [1.0,3.0,5e-3],
                             [1.0,4.0,5e-3],
                             [1.0,5.0,5e-3],
                             [1.0,6.0,5e-3]])

# Kernel: You can choose these names
         # rbf
         # linear
         # white
         # periodic
         # matern32
         # matern552
KernelName = "matern32"

# Convergence criteria
# The loop in Main is going to stop when std_yref (see Main) reaches this value
# std_yref: standard deviation of the reference output (mean temperature)
tolerance = 0.008 #0.003

