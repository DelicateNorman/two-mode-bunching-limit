"""Compare weighted intensities at the same density of zeros."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

fig = plt.figure(figsize=(10.4, 4.17))
ink = "#16304A"
fig.text(.027,.925,"Intensity at one zero per unit area",fontsize=16,weight="bold",color=ink)
fig.text(.028,.85,"Each panel has unit geometric mean. Dark points mark zeros.",fontsize=11,color=ink)
cmap=LinearSegmentedColormap.from_list("weight",["#122444","#03676d","#72c6aa","#f4e4a8","#fff4dc"])
for i,(u,y,title,value) in enumerate([(0,1,"Square",1.198140235),(.5,.875,"56 zeros in a square",1.185541379),(.5,np.sqrt(3)/2,"Triangular",1.185525395)]):
    ax=fig.add_axes([.028+i*.301,.14,.253,.631])
    grid=np.linspace(-1.6,1.6,351)
    z=(grid+1j*grid[:,None])*np.sqrt(y)+(1+u+1j*y)/2
    tau=u+1j*y
    z-=np.rint(z.imag/y)*tau
    h=sum(np.exp(1j*np.pi*(tau*m*m+2*m*z)) for m in range(-5,6))
    q=np.exp(2j*np.pi*tau)
    b=-np.pi*y/6+2*sum(np.log(abs(1-q**m)) for m in range(1,15))
    img=ax.imshow(abs(h)**2*np.exp(-2*np.pi*z.imag**2/y-b),origin="lower",cmap=cmap,vmin=0,vmax=2.1)
    ax.axis("off")
    fig.text(.028+i*.301,.085,title,color=ink,weight="bold",fontsize=11)
    fig.text(.028+i*.301,.024,f"Mean  {value:.9f}",fontsize=10,color=ink)
bar=fig.colorbar(img,cax=fig.add_axes([.914,.14,.016,.631]),ticks=np.arange(0,2.1,.5))
bar.outline.set_visible(False)
bar.ax.tick_params(colors=ink)
fig.savefig("cells.png",dpi=185)
