# -*- coding: utf-8 -*-
"""
Created on Mon Dec 15 09:44:15 2025

@author: ngb24190
"""

from delta_p_master import delta_p
from CoolProp.CoolProp import PropsSI
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl

plt.rcdefaults()
plt.style.use('default')

myColours = [
    "#1B365D",  
    "#D1493F",   
]

myGray = [0.3,0.3,0.3,1]


cm = 1/2.54  # centimeters in inches

mpl.rcParams.update({

    'axes.labelsize': 10,
    'xtick.labelsize': 8,
    'ytick.labelsize': 8,
    'legend.fontsize': 8,
    'legend.labelcolor': myGray,
    'text.color': myGray,
    'axes.edgecolor': myGray,
    'axes.spines.top':   False,
    #'axes.spines.right':   False,
    'axes.labelcolor': myGray,
    'xtick.color': myGray,
    'ytick.color': myGray,
    'font.family': 'Helvetica'
})
# =============================================================================
# Input data
# =============================================================================

# Constants

width = 16 * cm
height= 0.8 * width

fig,((ax1,ax2),(ax3,ax4))  = plt.subplots(2,2,figsize=(width, height), dpi=300)



for scenario,ax in zip(['SO','MC','DC','DO'],[ax1,ax2,ax3,ax4]):

    df = pd.read_csv(r'scenarios.csv',index_col=0)

    df = df.loc[scenario]
    
    p_init = df['P_initial (bar)']
    p_well = df['P_well (bar)']
    p_final = df['P_final (bar)']
    A = df['Pressure constraint factor, A']
    ic = df['Injectivity (m3/day/bar)']
    rho_co2 = PropsSI('D', 'T', df['Formation Temperature C']+273.15, 'P', df['P_initial (bar)']*1E5, 'CO2') # CO2 density, kg/m3
    
    v_well,t_D,t_D_out,p_out = delta_p(p_init,p_well,p_final,A,ic,rho_co2)
    
    valid_tD = p_out!=0
    
    ax.plot(t_D_out[valid_tD],np.cumsum(v_well)[valid_tD],c=myColours[0])
    ax.set_ylabel('CO$_2$ stored', color=myColours[0])
    ax.tick_params(axis='y', labelcolor=myColours[0])
    ax_twin = ax.twinx()
    ax_twin.plot(t_D_out[valid_tD],p_out[valid_tD],c=myColours[1])
    ax_twin.set_ylabel('Pressure (bars)', color=myColours[1])  # we already handled the x-label with ax1
    
    ax_twin.tick_params(axis='y', labelcolor=myColours[1])
    ax.set_xlim(1,30)
    ax.set_ylim(0,25)
    ax.set_xlabel('Year')
    ax.set_title(scenario,fontweight = 'bold')
    
plt.tight_layout()
plt.savefig('deltaP.png', dpi=300, bbox_inches="tight")