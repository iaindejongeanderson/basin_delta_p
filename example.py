from delta_p_master import delta_p
from CoolProp.CoolProp import PropsSI
import pandas as pd

# =============================================================================
# Input data
# =============================================================================

# Constants

df = pd.read_csv(r'scenarios.csv',index_col=0)

scenario = 'DC'

df = df.loc[scenario]

p_init = df['P_initial (bar)']
p_well = df['P_well (bar)']
p_final = df['P_final (bar)']
A = df['Pressure constraint factor, A']
ic = df['Injectivity (m3/day/bar)']
rho_co2 = PropsSI('D', 'T', df['Formation Temperature C']+273.15, 'P', df['P_initial (bar)']*1E5, 'CO2') # CO2 density, kg/m3

v_well,t_D,t_D_out,p_out = delta_p(p_init,p_well,p_final,A,ic,rho_co2)