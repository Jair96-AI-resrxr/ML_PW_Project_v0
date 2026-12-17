# Gaussian Process Temperature Field Reconstruction and Bayesian Quadrature for a Space Telescope Mirror

## Overview

This project investigates the reconstruction of a temperature field over a segmented space telescope mirror using **Gaussian Process (GP) regression**, **Bayesian quadrature (BQ)**, and **active learning**.

The physical system is inspired by the primary mirror of the James Webb Space Telescope (JWST), which consists of 18 hexagonal mirror segments. A finite element method (FEM) model is used to generate a reference temperature distribution over the mirror geometry. This reference solution is then used to simulate sparse temperature measurements, which are provided to a Gaussian Process model.

The objective is to investigate how accurately the temperature field can be reconstructed from a limited number of measurements, how accurately its spatially averaged temperature can be estimated, and whether active learning can reduce the number of measurements required.

The project combines numerical modelling and probabilistic machine learning to investigate the following question:

> **How effectively can Gaussian Process regression and Bayesian quadrature reconstruct the temperature field and estimate the spatially averaged temperature of a segmented telescope mirror from sparse measurements, and to what extent can active learning improve accuracy and reduce the number of measurements required?**

---

## Project workflow

The project is divided into two main stages:

1. **Finite Element Method (FEM):** solve the steady-state heat equation over the mirror geometry to obtain a reference temperature field.
2. **Machine Learning (ML):** reconstruct the temperature field from sparse observations using Gaussian Processes, estimate its spatial average using Bayesian quadrature, and select new observation locations through active learning.

The FEM solution acts as the reference field throughout the machine learning experiments.

---

## Physical model

### Geometry

The computational domain represents a segmented hexagonal telescope mirror, inspired by the JWST primary mirror geometry.

The geometry consists of 18 hexagonal mirror segments arranged in a honeycomb configuration, with a central hole. The coordinate origin is located at the centre of the hole.

The geometry and mesh are generated using Gmsh.

### Mathematical Model

The thermal behaviour of the telescope mirror is modelled using a two-dimensional, steady-state heat conduction equation over a simplified connected hexagonal mirror geometry:

$$
-\nabla\cdot(k\nabla T)=Q_{\mathrm{gen}}(x,y)
$$

where $T$ is the temperature field, $k$ is the effective thermal conductivity of beryllium, and $Q_{\mathrm{gen}}$ represents a spatially distributed thermal input.

The model includes the following boundary conditions:

- **Radiative heat exchange (Robin condition):**

  Represents the exchange of thermal energy between the mirror and its cold radiative environment. The effective environmental temperature is set to $T_\infty=36\ \mathrm K$.

$$
-k\nabla T\cdot\mathbf{n}=h_{\mathrm{rad}}(T-T_\infty)
$$

- **Conductive heat transfer through supports (Robin condition):**
  Represents heat exchange between the mirror and its mechanical support structure. The support temperature is assumed to be $T_s=60\ \mathrm K$.

$$
-k\nabla T\cdot\mathbf {n}=h_c(T-T_s)
$$

- **Adiabatic boundary condition (Neumann condition):**
  Assumes no heat transfer across the corresponding boundary. This condition is applied to the central opening as a simplifying approximation.

$$
-k\nabla T\cdot\mathbf {n}=0
$$

### Distributed Heat Source

The thermal input is represented by a Gaussian spatial distribution:

$$
Q_{\mathrm{gen}}(x,y)=Q_0
\exp\left[-\frac{(x-x_s)^2+(y-y_s)^2}{2\sigma^2}\right]
$$

where $Q_0=800\ \mathrm{W/m^2}$ controls the source magnitude, $(x_s,y_s)=(0,0)$ defines its centre, and $\sigma=2$ controls its spatial extent.

The source represents an effective distributed thermal input, rather than a direct representation of incident solar radiation. It allows nonuniform heating to be introduced across the mirror geometry.

### Model Parameters and Assumptions

The principal parameters are:

| Parameter | Value | Description |
|---|---:|---|
| $k$ | 100 W/(m·K) | Assumed effective thermal conductivity of cryogenic beryllium |
| $t$ | 0.008 m | Effective thickness approximation |
| $T_\infty$ | 36 K | Assumed effective radiative environment temperature |
| $T_s$ | 60 K | Assumed support temperature |
| $h_c$ | 70 W/(m²·K) | Effective support contact conductance |
| $h_{\mathrm{rad}}$ | 45 W/(m²·K) | Effective radiative boundary coefficient |
| $Q_0$ | 800 W/m² | Gaussian heat-source magnitude |
| $\sigma$ | 2 | Gaussian spatial scale |

The conductivity is an approximate value representative of cryogenic beryllium, rather than a measured property of the specific JWST mirror material at a particular temperature. The effective thickness is a modelling approximation, not the actual physical thickness of the lightweighted mirror segments.

The radiation and support coefficients are effective modelling parameters selected to obtain a representative nonuniform temperature distribution. They should not be interpreted as independently measured flight parameters.

Overall, this simplified thermal model provides a reference temperature field for investigating Gaussian Process reconstruction, Bayesian quadrature and active sensor placement.

### Reported temperature in each hexagon of the mirror
The model parameters were adjusted to replicate the temperature field over the mirror, as reported [here](https://scitechdaily.com/james-webb-space-telescope-is-chilling-out/?utm_source=chatgpt.com) by NASA on 9 February 2022:

<p align="center">
  <img src="Images/T.png" width="300">
</p>

### Mirror Geometry and FEM Reference Temperature Field
The heat transfer model described above, subject to the boundary conditions and model parameters, is solved using the Finite Element Method (FEM) using a structured mesh composed of 6,912 first-order triangles, for a total of 3,600 nodes.

<p align="center">
  <img src="Images/geometry.jpeg" width="44%">
  <img src="Images/fem.png" width="47%">
</p>

---

## Machine Learning methodology

### 1. Initial observations

A small set of nodes is initially selected from the FEM mesh.

At these locations, the corresponding FEM temperatures are extracted and supplied to the Gaussian Process model.

The initial dataset is defined as: $`\mathcal{D}_0=(\mathbf{x}_i,T_i)_{i=1}^{N_0}`$

where $\mathbf{x}_i$ denotes the spatial location of observation $(x_i,y_i)$, and $T_i$ is its corresponding temperature.

The initial observation locations provide the starting point for the iterative learning process.

---

### 2. Gaussian Process regression

Gaussian Process regression is used to infer the temperature field from the available observations.

The temperature field is modelled as a Gaussian process:

$$
f(\mathbf{x})\sim \mathcal{GP}\left(m(\mathbf{x}),k(\mathbf{x},\mathbf{x}')\right)
$$

where $m(\mathbf{x})$ is the mean function and $k(\mathbf{x},\mathbf{x}')$ is the covariance kernel.

Given observations $\mathcal{D}$, the GP provides a posterior distribution at unobserved locations:

$$
f_{\ast}|\mathcal{D} \sim \mathcal{N}(\mu_{\ast},K_{\ast})
$$

The posterior mean provides the reconstructed temperature field, while the posterior covariance quantifies the associated uncertainty.

Different covariance kernels and hyperparameter configurations can be investigated to evaluate their influence on reconstruction accuracy and convergence.

The hyperparameters control the assumed spatial correlation structure of the temperature field.

---

### 3. Bayesian quadrature

In addition to reconstructing the temperature field, the project aims to estimate its spatially averaged temperature.

The quantity of interest is:

$$
\overline{T}= \frac{1}{A_\Omega} \int_\Omega T(\mathbf{x})\,d\mathbf{x}
$$

where $A_\Omega$ is the area of the mirror domain.

Since the temperature field is modelled as a Gaussian process, its integral is also a Gaussian random variable. Bayesian quadrature uses the GP posterior to estimate the integral and quantify its uncertainty.

The posterior estimate of the domain-averaged temperature is: $\overline T|\mathcal D \sim \mathcal{N} \left( \mu_{\overline T} , \sigma_{\overline T}^2 \right) $

The FEM mesh is used to numerically evaluate the integration weights, allowing the GP posterior to be integrated over the computational domain.

This provides both an estimate of the average temperature and an uncertainty associated with that estimate.

---

### 4. Active learning and acquisition function

Active learning is used to determine where the next temperature observation should be collected.

Instead of selecting observation locations randomly, the model evaluates an acquisition function over the unobserved mesh nodes and selects the location expected to be most informative.

The acquisition strategy is designed to reduce uncertainty in the spatially averaged temperature, rather than solely reducing uncertainty in the pointwise temperature field.

For a candidate observation at node $j$, the uncertainty-reduction acquisition function is:

$$
\alpha(j)= \frac{Cov(\overline T,T_j|\mathcal D)^2}{Var(T_j|\mathcal D)}
$$

for noiseless observations and fixed GP hyperparameters.

The next observation is selected as: $j_{\mathrm{next}}= \arg\max_{j\notin\mathcal{O}}\alpha(j) $

where $\mathcal{O}$ is the set of nodes already observed.

The corresponding FEM temperature is then added to the dataset, the GP posterior is updated, and Bayesian quadrature is recomputed.

The procedure is repeated until the chosen convergence criterion is satisfied.

This approach allows the model to prioritise measurements that are expected to be most valuable for estimating the global quantity of interest.

---

## Iterative learning process

The active-learning procedure follows these steps:

1. Select the initial observation locations.
2. Extract the corresponding FEM temperatures.
3. Fit or update the Gaussian Process model.
4. Predict the temperature field over the mesh.
5. Estimate the spatially averaged temperature using Bayesian quadrature.
6. Evaluate the acquisition function over unobserved nodes.
7. Select the next observation location.
8. Extract the FEM temperature at the selected node.
9. Add the new observation to the dataset.
10. Repeat until convergence.

The resulting process progressively improves the reconstructed field and the estimate of its spatially averaged temperature.

---

## Requirements

The project uses Python and external software for numerical computation, meshing, and visualisation.

### Gmsh

[Gmsh](https://gmsh.info/) is used for geometry creation and mesh generation.

It is required if you intend to modify the geometry or regenerate the mesh. If the project already includes the generated mesh and the FEM code reads it directly, Gmsh may not be required for every execution, depending on the implementation.

### ParaView

[ParaView](https://www.paraview.org/) is used to visualise the FEM temperature field, GP reconstruction, and observation locations through VTK files.

It is not required for the numerical computations themselves, but it is recommended for visualising and analysing the results.

### Gnuplot
[Gnuplot](http://www.gnuplot.info) is used to generate high-quality graphs as a command-line tool that exports the results in LaTeX format, so that the graphs can be incorporated into a PDF report.

---

## Running the project

The project contains two main workflows: the FEM simulation and the machine learning reconstruction.

### 1. FEM simulation

The FEM solver computes the reference steady-state temperature field.

From the project root directory, run:

```bash
# Eliminates results from previous simulation
cd FEM/Result
rm -f *.vtk
cd ../Codes

# Activate your Python environment (EDIT this accordingly)
source /path/to/your/venv/bin/activate
python MainSteady.py
```

After the simulation has completed, open ParaView to visualise the FEM results:

```bash
cd ../Result
paraview
```

The VTK files generated by the FEM solver can be loaded into ParaView to inspect the mesh and temperature distribution.

> Replace `/path/to/your/venv/bin/activate` with the activation path of your own Python environment.

---

### 2. Machine Learning simulation

The machine learning workflow uses the FEM solution to simulate sparse observations and reconstruct the temperature field.

From the project root directory, run:

```bash
# Activate your Python environment (EDIT this accordingly)
cd ML
source /path/to/your/venv/bin/activate

# Remove previous GP results
rm -r Results/Experiment*
rm -r Results/error*

# Run the machine learning workflow
python Main.py
```

Once the computation has completed, open ParaView:

```bash
paraview
```

The generated VTK files can be loaded to visualise:

- The GP reconstructed temperature field.
- The FEM reference temperature field.
- The observation locations.
- The evolution of the observation locations during the active-learning process.

The observation markers can be displayed over the temperature field to visualise how the acquisition function progressively selects new measurement locations. 

This code also plots the simple regret of the mean temperature and the RMSE of the nodal temperature for several experiments changing the length-scale hyperparameter in the Parameters.py file. To plot this results in terminal go to the Gnuplot folder and run the following commands: 

```bash
cd Gnuplot
gnuplot error.plt
gnuplot rmse.plt
gnuplot err_rmse.plt
cd TexFiles
pdflatex document.tex
open document.pdf
```

---

## Visualisation

ParaView is used to inspect the generated VTK datasets. Visualisation steps include:

1. Load the generated `.vtk` files.
2. Apply the temperature field as the colouring variable.
3. Use the `Threshold` filter to isolate observation points.
4. Display the observation points using a point-based representation.
5. Use the `Transform` filter to place the threshold layer above the temperature field, and apply a small visual offset (z-direction) to make observation markers visible.

The observation locations provide a visual representation of the active-learning process.

---

## Objectives and evaluation

The project evaluates the performance of GP reconstruction and active learning through:

- Reconstruction accuracy relative to the FEM reference solution.
- Estimation accuracy of the spatially averaged temperature.
- Estimation accuracy of the temperature field over the mirror.
- Posterior uncertainty associated with Bayesian quadrature.
- Number of observations required to reach convergence.
- Spatial distribution of the selected observations.

The main objective is to determine whether a Bayesian active-learning strategy can estimate the spatially averaged temperature and the domain temperature accurately while reducing the number of measurements required.

---

## Scope and limitations

The FEM model is used as a reference numerical solution rather than a complete high-fidelity thermal model of the JWST primary mirror.

The geometry and thermal boundary conditions are simplified to provide a controlled test environment for the GP reconstruction, Bayesian quadrature, and active-learning methods.

The project focuses on the efficiency and accuracy of sparse field reconstruction and spatial integration. It does not aim to optimise the computational cost of the FEM solution itself.

---

## Preliminary Results and Visualisation

### Gaussian Process Reconstruction and Active Learning

<p align="center">
  <img src="Images/gp2.png" width="30%">
  <img src="Images/gp3.png" width="30%">
  <img src="Images/gp4.png" width="30%">
</p>

<p align="center">
  <img src="Images/gp5.png" width="30%">
  <img src="Images/gp6.png" width="30%">
  <img src="Images/gp7.png" width="30%">
</p>

<p align="center">
  <img src="Images/gp8.png" width="30%">
  <img src="Images/gp9.png" width="30%">
  <img src="Images/gp10.png" width="30%">
</p>

<p align="center">
  <img src="Images/gp11.png" width="30%">
  <img src="Images/gp12.png" width="30%">
  <img src="Images/gp40.png" width="30%">
</p>

#### Absolute error of the mean temperature from the GP with respect to FEM for several lenght-scales

<p align="center">
  <img src="Images/error.png" width="500">
</p>

#### RMSE of the nodal temperature from the GP with respect to FEM for several lenght-scales

<p align="center">
  <img src="Images/rmse.png" width="500">
</p>

---

## Author

Developed as a project for the **Machine Learning and the Physical World** module 2026-1 offered by **The University of Manchester** and **The University of Cambridge**.

The project combines finite element modelling, Gaussian processes, Bayesian quadrature, and active learning to investigate sparse reconstruction of physical fields.