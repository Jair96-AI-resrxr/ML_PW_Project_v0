import numpy as np
from Parameters import nod_e,typeE_Paraview
from LoadData import nodes,nelements,elements

def WriteVTK(x,fi_GP,fi_FEM,VTKfile,obs):
    # Write the VTK file
    # obs: Indices of observed data

    if obs is None:
        obs = np.array([], dtype=int)

    obs = np.asarray(obs, dtype=int)

    n_obs = len(obs)
    total_points = nodes + n_obs
    total_cells = nelements + n_obs

    # Total CELLS size:
    # FEM elements + observation vertex cells
    total_cell_size = nelements * (nod_e + 1) + 2 * n_obs

    with open(VTKfile, 'w') as file:

        file.write("# vtk DataFile Version 2.0\n")
        file.write("Datos Jair\n")
        file.write("ASCII\n")
        file.write("DATASET UNSTRUCTURED_GRID\n")

        # --------------------------------------------------
        # POINTS: original FEM nodes + observation points
        # --------------------------------------------------
        file.write(f"POINTS {total_points} float\n")

        # Original FEM points
        for i in range(nodes):
            file.write(
                f"{x[i][0]:15.8f}"
                f"{x[i][1]:15.8f}"
                f"{0.0:15.8f}\n"
            )

        # Observation points (duplicate coordinates of FEM nodes)
        for i in obs:
            file.write(
                f"{x[i][0]:15.8f}"
                f"{x[i][1]:15.8f}"
                f"{0.0:15.8f}\n"
            )

        # --------------------------------------------------
        # CELLS: original FEM elements + observation vertices
        # --------------------------------------------------
        file.write(f"CELLS {total_cells} {total_cell_size}\n")

        # Original FEM cells
        for i in range(nelements):
            file.write(
                f"{nod_e:2d}"
                + ''.join(f"{elements[i, j]:6d}" for j in range(nod_e))
                + "\n"
            )

        # Observation vertices
        for i in range(n_obs):
            point_id = nodes + i
            file.write(f"1 {point_id}\n")

        # --------------------------------------------------
        # CELL_TYPES
        # --------------------------------------------------
        file.write(f"CELL_TYPES {total_cells}\n")

        # Original FEM cell types
        for i in range(nelements):
            file.write(f"{typeE_Paraview:2d}\n")

        # VTK_VERTEX = 1
        for i in range(n_obs):
            file.write("1\n")

        # --------------------------------------------------
        # POINT_DATA
        # --------------------------------------------------
        file.write(f"POINT_DATA {total_points}\n")

        # Posterior temperature field
        file.write("SCALARS Temperature float 1\n")
        file.write("LOOKUP_TABLE default\n")

        # Temperatures on the original FEM nodes
        for i in range(nodes):
            file.write(f"{fi_GP[i]:20.10f}\n")

        # Values at observation points
        for i in obs:
            file.write(f"{fi_GP[i]:20.10f}\n")

        # Error of the posterior temperature field
        file.write("SCALARS Error float 1\n")
        file.write("LOOKUP_TABLE default\n")

        # Error on the original FEM nodes
        for i in range(nodes):
            file.write(f"{fi_GP[i]-fi_FEM[i]:20.10f}\n")

        # Values at observation points
        for i in obs:
            file.write(f"{fi_GP[i]-fi_FEM[i]:20.10f}\n")

        # Observation flag:
        # 0 = original FEM nodes
        # 1 = observation points
        file.write("SCALARS ObservationFlag int 1\n")
        file.write("LOOKUP_TABLE default\n")

        for i in range(nodes):
            file.write("0\n")

        for i in range(n_obs):
            file.write("1\n")
