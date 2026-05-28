# -*- coding: utf-8 -*-

from __future__ import division
import os
from pylab import *
import numpy as np
import matplotlib.pyplot as plt
from scipy.constants import hbar
from matplotlib.colors import LogNorm
import sys
import pandas as pd
import heterodyne as heterodyne
# from wiki_helper import save_figure_for_wiki
from scipy import signal
from scipy.optimize import curve_fit

cmapV = plt.cm.Blues_r
cmapV.set_bad('black',1.)       
cmapH = plt.cm.Oranges_r
cmapH.set_bad('black',1.)   


if __name__ == "__main__":
    path = "heterodyne" # set current directory as path
    
    
    LOAD_AGAIN = True
    if LOAD_AGAIN:
        det = []
        amplitude_list = []
        phase_list = []
    
        filenumber = len([f for f in os.listdir(path) if f.endswith('.tgz')])
    
        for filename in np.sort(os.listdir(path)):
            if filename.endswith(".tar"):
                het = heterodyne.heterodyne_data("heterodyne/"+filename)
                detuning = het.get_variable("PD_Det1Start")
                count = het.get_variable("Count")
                if count > 0:
                    det.append(detuning)
    
                    bin_size = 5e-5
                    cavity = 2
    
                    alpha, phase = het.get_fields(cavity, bin_size, unwrap = True)
                    phase = phase-phase[-1]
                    
                    t_max = het.get_variable("Heterodyne_SamplingTime")
                    time = linspace(0,t_max, len(alpha))
                    
                    amplitude_list.append(abs(alpha)**2)
                    phase_list.append(phase)
    
                    if False:
                        if detuning < 0 and detuning > -4:
                            colors = np.arange(len(alpha))
                            fig = plt.figure(figsize= (10,5) )   
                            TP_max = het.get_variable("TransversePump_Power")
                            ax1 = fig.add_subplot(121)
                            ax1.set_title("amplitude")
                            ax1.set_xlabel("TP power (V)")
                            ax1.plot(linspace(0,TP_max,len(alpha)), alpha*1e3, "-", alpha=0.5)
                            ax1.scatter(linspace(0,TP_max,len(alpha)), alpha*1e3, c=colors,cmap='viridis', alpha=0.9)
                            ax2 = fig.add_subplot(122, projection='polar')
                            ax2.set_title("amplitude and phase")
                            ax2.plot(phase*pi, alpha*1e3, alpha=0.5)                
                            ax2.scatter(phase*pi, alpha*1e3, c=colors,cmap='viridis', alpha=0.9)
                            fig.suptitle('Cavity Detuning = {:2.2f} MHz'.format(detuning))
                            #ax.set_facecolor('black')
                            #ylim(0,50)
                            plt.show()
                    print ("detuning", detuning) 
    
                plt.show()
        TP_max = het.get_variable("TransversePump_Power")
        

        
        VOLTAGE_TO_Er = 1
        
            #pump_power_max = data[0,0]
        Er_max = TP_max*VOLTAGE_TO_Er
            
        
            
        lista = [{'detuning': det[i], 'photons': line} for i, line in enumerate(amplitude_list)]
        df1 = pd.DataFrame(lista)
        lista = [{'detuning': det[i], 'phase': line} for i, line in enumerate(phase_list)]
        df2 = pd.DataFrame(lista)
        
        mask = (df1.detuning < 10)
        df1 = df1.loc[mask]
        df2 = df2.loc[mask]
            
        test1 = df1.groupby('detuning')['photons'].apply(np.mean).reset_index()
        
        test2 = df2.groupby('detuning')['phase'].apply(np.mean).reset_index()
    
 
    fig, ax = subplots(1,2,figsize=(9,4))
    x = linspace(0,Er_max,len(test1.photons.values[0]))


    cavity_lattice = asarray([p*1 for i, p in enumerate(test1.photons.values)])
    n_plot = ax[0].pcolormesh(x,test1.detuning.values,cavity_lattice*1e6,
                         cmap = "magma", norm = LogNorm(vmin = 1e-1))
    colorbar(n_plot, ax = ax[0], label = r"Cavity ($mV^2$)")
    
    import matplotlib.colors as colors
    #cmap = colors.ListedColormap(['w', 'C0','k', 'C1'])
    #boundaries = [-1, -0.5, 0, 0.5, 1]
    #norm = colors.BoundaryNorm(boundaries, cmap.N, clip=True)
    
    phase_PD = asarray([i for i in test2.phase.values])
    phase_plot = ax[1].pcolormesh(x,test2.detuning.values,phase_PD,
                         #cmap = cmap, norm = norm)   
                         cmap = "RdBu")   
    colorbar(phase_plot, ax = ax[1], label = r"$\phi / \pi$")
    ax[0].set_xlabel(r'Transverse pump (V)')
    ax[0].set_ylabel('$\Delta_c$ (MHz)')    
    ax[1].set_xlabel(r'Transverse pump (V)')
    ax[1].set_ylabel('$\Delta_c$ (MHz)')
    ax[0].set_title(r'amplitude ')    
    ax[1].set_title(r'phase')
    tight_layout()
    fig.savefig("PD.png")
    show()
    """
    fig, ax = subplots(1,1,figsize=(5,5))
    ax.plot(Michelson,det)
    ax.set_xlabel("Michelson photodiode (V)")
    ax.set_ylabel("$\Delta_c$ (MHz)")
    """
    save_figure_for_wiki(fig)
