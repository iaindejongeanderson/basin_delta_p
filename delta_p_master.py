import numpy as np

def dimensionless_pressure(t_D):
    if t_D == 0:
        t_D = 0.25 * 1.781
    return 1/2 * np.log((4*t_D)/1.781)

def delta_p(p_init,p_well,p_final,A,inj,rho_co2):
    
    # preallocate outputs
    t_D_out = np.zeros(31)
    p_out = np.zeros(31)
    v_well = np.zeros(31)
    
    # initial conditions
    t_D = 0
    p_res = p_init
    
    # main function
    #while (p_res < min(p_final,p_well)) and (t_D <= 30):
    while (p_res < p_final) and (t_D <= 30):
        p_D = dimensionless_pressure(t_D)
        p_res = p_init + (A * p_D)
        rate = inj * (p_well - p_res)
        
        v_well[t_D]=(365 * rho_co2 * rate) * 1e-9
        t_D_out[t_D]=t_D
        p_out[t_D]=p_res
        
        t_D = t_D + 1
        
    if t_D == 31:
        print("no pressure constraint, sim runs for full 30 years")
    else:
        print("sim stops after ",t_D-1,' years')
        print(f'maximum dP = {np.round(p_out[t_D-1],0)}')

    v_well = np.array(v_well)    
    cumulative_storage = np.round(sum(v_well[v_well>0]),2)
    print('CO2 stored = ',cumulative_storage,' Mt')
        
    return v_well,t_D,t_D_out,p_out







