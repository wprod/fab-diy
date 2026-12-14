"""Dessine docs/img/pignon-poulie-v3.png (demi-coupe du pignon-poulie renforcé, voir docs/pignon-poulie.md)."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
fig,ax=plt.subplots(figsize=(12,6.4),dpi=150)
# half-section above axis (y = radius). x=0 free end (bolt head side), x=45 plate side
steel=[(0,10.75),(10,10.75),(10,10.5),(15,10.5),(15,9.5),(33,9.5),(33,18.5),(45,18.5),(45,22.5),(25,22.5),(25,12.9),(0,12.9)]
ax.add_patch(Polygon(steel,closed=True,fc='#c9d3de',ec='k',lw=1.2,hatch='///'))
teeth=[(0,12.9),(25,12.9),(25,17),(0,17)]
ax.add_patch(Polygon(teeth,closed=True,fc='#e8a44a',ec='k',lw=1,alpha=.55))
pul=[(25,22.5),(45,22.5),(45,61),(25,61)]
ax.add_patch(Polygon(pul,closed=True,fc='#dfe6c8',ec='k',lw=1.2,hatch='\\\\'))
ax.add_patch(Polygon([(25,61),(45,61),(45,63.1),(25,63.1)],closed=True,fc='#b9c48a',ec='k',lw=.8))
for xp in (36,):
    ax.plot([25,45],[22.5,22.5],'r-',lw=2.2)
ax.plot([-4,50],[0,0],'k-.',lw=.8)
def dim(x1,x2,y,t,off=1.2):
    ax.annotate('',xy=(x1,y),xytext=(x2,y),arrowprops=dict(arrowstyle='<->',lw=.8))
    ax.text((x1+x2)/2,y+off,t,ha='center',fontsize=8)
dim(0,45,-6,'45 (inchangé)'); dim(0,25,-11,'denture 25 (au lieu de 20)'); dim(25,45,-16,'poulie 20 (inchangée)')
dim(0,10,3,'Ø21,5'); dim(10,15,6,'Ø21 H7\n6801',.6); dim(15,33,3,'Ø19 (entretoise C)'); dim(33,45,12,'Ø37 H7  6301',.6)
def lab(xy,xyt,t):
    ax.annotate(t,xy=xy,xytext=xyt,fontsize=8,ha='left',va='center',arrowprops=dict(arrowstyle='-',lw=.6,color='0.3'))
lab((12,15.5),(-30,30),'denture M2 Z15 (Ø34 en tête), 25 de large,\nau ras du bout libre ; nitrurée ≥ 600 HV')
lab((20,11.5),(-30,20),'âme : acier 42CrMo4 traité (≈ 300 HB),\nune seule pièce avec la denture')
lab((36,22.6),(52,12),'joint Ø45 H7/h6 collé Loctite 648\n+ 3 goupilles Ø4 × 16 à cheval\nsur le joint, posées côté plaque')
lab((40,45),(52,45),'poulie alu HTD-5M 80 dents\n(marque européenne), 20 de large,\nalésée Ø45 H7')
ax.text(-3,-1.8,'côté tête de vis\n(bout libre)',fontsize=7,ha='left',va='top')
ax.text(46,-1.8,'côté plaque',fontsize=7,ha='left',va='top')
ax.set_xlim(-32,80); ax.set_ylim(-19,66); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('Pignon-poulie renforcé (v3) — demi-coupe, cotes en mm (rayons dessinés, diamètres cotés)',fontsize=10)
plt.tight_layout(); plt.savefig('/home/user/fab-diy/docs/img/pignon-poulie-v3.png'); print('ok')
