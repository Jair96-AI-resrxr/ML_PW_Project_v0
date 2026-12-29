import numpy as np
from CovarianceKernels import Kernel
from Parameters import mean_prior

def MyGP_pos(k_type,x,y,x_star,theta):
    # x --> training inputs
    # y --> training outputs
    # x_star --> test inputs
    # theta --> [var,l,noise_std]
    # yref --> value of reference by Bayesian cuadrature
    # k_type: "rbf", "linear", "white", "periodic"

    # Covariance matrices
    k_xx = Kernel(k_type,x,x,theta)
    k_star_x = Kernel(k_type,x_star,x,theta)
    k_x_star = Kernel(k_type,x,x_star,theta)
    k_star_star = Kernel(k_type,x_star,x_star,theta)

    # Include observation noise in the training covariance
    k_mod = k_xx + theta[2]**2 * np.eye(len(x))
    # Small numerical jitter helps stabilise the matrix inversion
    k_mod = k_mod + 1e-6 * np.eye(k_mod.shape[0])

    # prior mean
    mu_prior_x = np.ones(len(x))
    mu_prior_star = np.ones(len(x_star))
    mu_prior_x = mean_prior*mu_prior_x
    mu_prior_star = mean_prior*mu_prior_star

    # posterior mean
    mu_star = mu_prior_star + np.dot(k_star_x,np.linalg.solve(k_mod,(y-mu_prior_x)))

    # posterior covariance
    K_star = k_star_star - np.dot(k_star_x,np.linalg.solve(k_mod, k_x_star))

    # Remove small numerical asymmetries
    K_star = (K_star + K_star.T) / 2

    return mu_star, K_star