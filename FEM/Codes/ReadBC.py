import numpy as np
from Parameters import dof_node

def BoundaryConditions():
    #f saves the external force x-direction and y-direction from BC file
    with open('../output_mesh/num_dirichlet.dat', 'r') as file:
        BC_Dirichlet = int(file.readline().strip())

    with open('../output_mesh/num_newmann.dat', 'r') as file:
        BC_Newmann = int(file.readline().strip())

    with open('../output_mesh/num_radiation.dat', 'r') as file:
        BC_rad = int(file.readline().strip())

    with open('../output_mesh/num_support.dat', 'r') as file:
        BC_sup = int(file.readline().strip())

    with open('../output_mesh/bordes.dat', 'r') as file:
        bordes = int(file.readline().strip())

    piv1 = BC_Dirichlet
    piv2 = BC_Dirichlet + BC_Newmann
    piv3 = BC_Dirichlet + BC_Newmann + BC_rad

    fN = np.empty((BC_Newmann, dof_node))
    fR = np.empty((BC_rad, dof_node))
    fS = np.empty((BC_sup, dof_node))
    U = np.empty((BC_Dirichlet, dof_node))
    BC_val = np.empty(dof_node)

    with open('../Input/BC.dat', 'r') as file:
        file.readline()
        file.readline()
        file.readline()

        for i in range(bordes):
            values = file.readline().split()
            surface = int(values[0])
            condition = int(values[1])
            BC_val = np.array([
                float(value.replace('d', 'e').replace('D', 'E'))
                for value in values[2:2 + dof_node]
            ])

            print("Surface: ", surface, " Condition: ", condition, " BC_val: ", BC_val)

            if condition > piv1 and condition <= piv2:
                for j in range(dof_node):
                    fN[condition - piv1 - 1, j] = BC_val[j]
            elif condition > piv2 and condition <= piv3:
                for j in range(dof_node):
                    fR[condition - piv2 - 1, j] = BC_val[j]
            elif condition > piv3:
                for j in range(dof_node):
                    fS[condition - piv3 - 1, j] = BC_val[j]
            else:
                for j in range(dof_node):
                    U[condition - 1, j] = BC_val[j]

    return BC_Dirichlet, BC_Newmann, BC_rad, BC_sup, U, fN, fR, fS
