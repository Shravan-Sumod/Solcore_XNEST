import numpy as np
from solcore.light_source import LightSource
from solcore.constants import q, h, c, kb
import matplotlib.pyplot as plt
import seaborn as sns
wl=np.linspace(280, 4000, 4000)
light_source=LightSource(source_type='standard',x=wl,output_units='photon_flux_per_nm',version='AM1.5g')
wl,Net_Flux=light_source.spectrum(wl)
def ev_energy(wl=wl):
    return h*c/(wl*1e-9)/q
Eg_test=np.linspace(0.5, 3, 100)
def Jsc(wl, F, Eg=1.42):#Default silicon energy band gap(1.12ev)
    return ( q* np.trapezoid(F[ev_energy(wl) > Eg], wl[ev_energy(wl) > Eg]))
print(Jsc(wl,Net_Flux)/10,'mA/cm2')
Jsc_test=np.array([Jsc(wl,Net_Flux,x)/10 for x in Eg_test])
sns.set_style
sns.set_style('darkgrid')
sns.set_context('paper')
sns.lineplot(x=Eg_test, y=Jsc_test,label='Jsc(ma/cm2) VS Eg(eV)',color='green',linewidth=2)
plt.xlabel('Eg(eV)')
plt.ylabel('Jsc(ma/cm2')
plt.title('Jsc(ma/cm2) VS Eg(eV)')
plt.legend()
plt.show()

