"""Inputs shared by CKDT calculations. 'assumption' marks an unsourced placeholder."""
G = 9.81                    # m/s2
RHO_CRUST = 2800.0          # kg/m3, mean density of the sinking crust (Section 15.2)
RHO_LOWER = 3000.0          # kg/m3, converting lower crust (assumption)
CP_ROCK = 1000.0            # J/kg/K (assumption)
KAPPA = 1e-6                # m2/s, thermal diffusivity (Section 3.2)
MOHO_DEPTH = 39e3           # m, craton median, CRUST1.0 (Section 19)
LOWER_CRUST = 11.2e3        # m, continental median, CRUST1.0 (Section 34)
FLOOD_SECONDS = 150 * 86400
