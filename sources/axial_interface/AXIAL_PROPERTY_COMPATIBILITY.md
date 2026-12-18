# Radial equivalent properties do not determine axial transport

This is a method constraint for the next model decision, not a changed input or a simulation result. Read README.md and the complete case record linked there first. SOURCE_CHECK.json binds the retained input and reduction inventory. The four junction components already combine multiple side-wall paths through equivalent conductivity tables and aggregated exterior terms.

For conduction-only path p, let R_cond,p be its declared radial resistance in K/W. When those paths share the same endpoint temperatures, their parallel radial conductance G_r,eq, in W/K, obeys

$$
G_{r,\mathrm{eq}}=\sum_p R_{\mathrm{cond},p}^{-1}.
$$

An equivalent conductivity can preserve this radial relation for the declared surrogate geometry. It does not independently establish axial transport. For a solid with axial conductivity k_z in W/(m K), axial area A_s in m² and temperature gradient dT/dz in K/m, the axial heat rate is

$$
Q_z=-k_z A_s\frac{dT}{dz}.
$$

The radial conductance identity supplies neither the independent axial area/connectivity nor an axial conductivity law. If a future two-dimensional material operator uses the retained scalar equivalent conductivity in both directions, the radial reduction factors would also affect axial transport. The physical legitimacy of that use must be checked; it does not follow from matching radial resistance. The precise installed operator remains unqualified at source level in this package, so no claim is made here about an observed compiled axial heat rate.

Retain the baseline while resolving this issue. A new axial model needs explicit directional transport, geometry and reassignment of each moved path, or another supported conservative formulation. Changing dim_wall or adding axial elements is a model decision when it changes those terms; it cannot be presented as an innocuous mesh refinement. A tiny constant-property cylindrical component diagnostic could qualify a documented native capability without applying the folded radial tables to a new physical direction. That diagnostic is only a candidate source-preparation task, not a selected run or a replacement for the CFD comparison.

No source table, gate, coefficient, branch geometry, runtime authority or earlier prediction was changed.
