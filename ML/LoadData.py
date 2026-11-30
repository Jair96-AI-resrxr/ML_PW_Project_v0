import numpy as np
# Read the number of nodes and elements
with open("../FEM/output_mesh/num_nodes.dat", "r") as f:
    nodes = int(f.readline().strip())
with open("../FEM/output_mesh/num_elements.dat", "r") as f:
    nelements = int(f.readline().strip())

# Read the mean temperature from FEM simulation
with open("../FEM/Result/Tmean.dat", "r") as f:
    yrefFEM = float(f.readline().strip())

# Read the matrix of elements
elements = np.loadtxt('../FEM/output_mesh/elements.dat', dtype=int)
elements = np.atleast_2d(elements)

# Read the matrix of coordinates
coords = np.loadtxt('../FEM/output_mesh/coords.dat')
coords = np.atleast_2d(coords)