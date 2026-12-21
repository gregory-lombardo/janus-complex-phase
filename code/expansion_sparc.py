import numpy as np, csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
import matplotlib.pyplot as plt
from scipy.optimize import least_squares
from scipy import stats

G = 4.30091727e-6
# galaxy: L(1e9 Lsun), MHI(1e9 Msun), SBeff, SBdisk, Rdisk, Inc, Vflat
META = {
'DDO064':(0.157,0.211,17.41,151.65,0.69,60,46.1),
'NGC3741':(0.028,0.182,42.94,143.49,0.20,70,50.1),
'D631-7':(0.196,0.290,20.93,115.04,0.70,59,57.7),
'UGCA442':(0.140,0.263,7.60,116.10,1.18,64,56.4),
'UGC07603':(0.376,0.258,81.81,520.99,0.53,78,61.6),
'NGC3109':(0.194,0.477,11.40,140.87,1.56,70,66.2),
'DDO161':(0.548,1.378,20.74,169.37,1.22,70,66.3),
'UGC00731':(0.323,1.807,25.63,82.57,2.30,57,73.3),
'UGC07151':(2.284,0.616,76.71,965.67,1.25,90,73.5),
'UGC07524':(2.436,1.779,29.71,106.86,3.46,46,79.5),
'UGC06446':(0.988,1.379,37.05,86.46,1.49,51,82.2),
'F583-1':(0.986,2.126,11.19,60.93,2.36,63,85.8),
'NGC0100':(3.232,1.990,64.99,1193.52,1.66,89,88.1),
'UGC05005':(4.100,3.093,25.63,65.59,3.20,41,98.9),
'UGC07399':(1.156,1.640,28.74,113.98,1.27,55,103.0),
'NGC0024':(3.889,0.676,151.65,1182.58,1.34,64,106.3),
'ESO116-G012':(4.292,1.083,90.54,1320.78,1.51,74,109.1),
'NGC4183':(10.838,1.483,86.46,1098.58,2.79,82,110.6),
'NGC6503':(12.845,1.744,774.16,398.87,2.16,74,116.3),
'NGC4559':(19.377,5.811,211.27,1602.62,2.10,67,121.2),
'UGC00128':(12.020,7.431,20.36,88.89,5.95,57,129.3),
'NGC2403':(10.041,3.199,341.06,1408.74,1.39,63,131.2),
'NGC3917':(21.966,2.675,112.94,1226.96,2.63,79,135.9),
'F571-8':(10.164,1.782,825.71,87.26,3.56,85,139.7),
'NGC3198':(38.279,10.869,178.99,1602.62,3.14,73,150.1),
'NGC4100':(59.394,3.102,328.00,8970.78,1.74,73,158.2),
'NGC3893':(58.525,5.799,1573.37,2055.09,2.43,49,174.0),
'ESO079-G014':(51.733,3.140,157.34,2295.25,5.08,79,175.0),
'NGC5055':(152.922,11.722,282.23,1383.02,3.20,55,179.0),
'NGC2903':(81.863,2.552,632.16,1193.52,2.33,66,184.6),
'NGC5033':(110.509,11.314,2036.24,614.94,5.16,66,194.2),
'NGC5371':(340.393,11.180,560.83,1395.82,7.44,53,209.5),
'NGC5907':(175.425,21.025,449.60,8646.29,5.34,88,215.0),
'NGC3953':(141.301,6.170,587.26,1999.08,4.89,62,220.8),
'NGC7331':(250.631,11.067,2470.76,1806.47,5.02,75,239.0),
'IC4202':(179.749,12.326,391.59,8888.53,4.78,90,242.6),
'NGC5005':(178.720,1.280,1789.91,96.57,9.45,68,262.2),
'NGC2841':(188.121,9.775,983.63,4751.49,3.64,76,284.8),
'NGC5985':(208.728,11.586,288.95,1461.61,7.01,60,293.6),
'ESO563-G021':(311.177,24.298,429.37,6558.89,5.45,83,314.6),
}
GALAXIES = list(META.keys())
assert len(GALAXIES) == 40
for g,(L,MHI,SB,SBd,Rd,Inc,Vf) in META.items():
    META[g] = dict(L=L,MHI=MHI,SBeff=SB,SBdisk=SBd,Rdisk=Rd,Inc=Inc,Vflat=Vf,
                   Mb=0.5*L+1.33*MHI, fgas=1.33*MHI/(0.5*L+1.33*MHI))

DATA={}
for g in GALAXIES:
    arr=np.loadtxt(ROOT/'data/sparc_extracted'/f'{g}.csv', delimiter=',', skiprows=1)
    if arr.ndim==1: arr=arr[None,:]
    assert arr.shape[1]==6 and np.all(np.diff(arr[:,0])>0) and np.all(np.isfinite(arr)), (g,arr.shape)
    DATA[g]=arr
print('Galaxies:',len(GALAXIES),'points totaux:',sum(len(v) for v in DATA.values()))
print('N points min/max:',min(len(v) for v in DATA.values()),max(len(v) for v in DATA.values()))

def vbar2(d, ups):
    return d[:,3]*np.abs(d[:,3]) + ups*d[:,4]**2 + 1.4*ups*d[:,5]**2
def halo2(model, r, p):
    if model=='phase':
        R,vinf=p; xx=r/R
        return vinf**2*(1-np.arctan(xx)/xx)
    if model=='nfw':
        V200,c=p; R200=V200/0.73; xx=r/R200; cx=c*xx
        return V200**2*(np.log1p(cx)-cx/(1+cx))/(xx*(np.log1p(c)-c/(1+c)))
    if model=='burkert':
        r0,vB=p; xx=r/r0
        return vB**2*(np.log1p(xx)+0.5*np.log1p(xx**2)-np.arctan(xx))/xx
    raise ValueError(model)
BOUNDS={'phase':[(0.03,80),(5,600)], 'nfw':[(10,600),(1,60)], 'burkert':[(0.05,100),(5,900)]}

def fit(d, sigma, model, ups_mode):
    vmax=d[:,1].max()
    if model=='phase':
        starts=[(R,v) for R in (0.7,3,10) for v in (0.8*vmax,1.2*vmax)]
    elif model=='burkert':
        starts=[(R,v) for R in (0.7,3,10) for v in (1.2*vmax,1.9*vmax)]
    else:
        starts=[(V,c) for V in (0.8*vmax,1.6*vmax) for c in (3,8,20)]
    ups_starts=[0.5] if ups_mode=='fixed' else [0.35,0.6]
    lo=[np.log10(b[0]) for b in BOUNDS[model]]; hi=[np.log10(b[1]) for b in BOUNDS[model]]
    if ups_mode!='fixed':
        lo.append(np.log10(0.05)); hi.append(np.log10(1.5))
    def resid(q):
        p=10**q[:2]; ups=0.5 if ups_mode=='fixed' else 10**q[2]
        vm=np.sqrt(np.maximum(vbar2(d,ups)+halo2(model,d[:,0],p),1e-9))
        res=(d[:,1]-vm)/sigma
        if ups_mode=='prior':
            res=np.append(res,(np.log10(ups)-np.log10(0.5))/0.15)
        return res
    best=None
    for s in starts:
        for u in ups_starts:
            q0=[np.log10(np.clip(s[0],BOUNDS[model][0][0]*1.01,BOUNDS[model][0][1]*0.99)),
                np.log10(np.clip(s[1],BOUNDS[model][1][0]*1.01,BOUNDS[model][1][1]*0.99))]
            if ups_mode!='fixed': q0.append(np.log10(u))
            try:
                sol=least_squares(resid,q0,bounds=(lo,hi),xtol=1e-12,ftol=1e-12,gtol=1e-12,max_nfev=2000)
            except Exception:
                continue
            if best is None or sol.cost<best.cost: best=sol
    q=best.x; p=10**q[:2]; ups=0.5 if ups_mode=='fixed' else 10**q[2]
    vm=np.sqrt(np.maximum(vbar2(d,ups)+halo2(model,d[:,0],p),1e-9))
    chi2=np.sum(((d[:,1]-vm)/sigma)**2)
    npar=2 if ups_mode=='fixed' else 3; dof=max(len(d)-npar,1)
    boundary=[i for i,(a,b) in enumerate(BOUNDS[model])
              if q[i]<=np.log10(a)+0.01 or q[i]>=np.log10(b)-0.01]
    # covariance approx in log10 params
    sig_logpar=np.full(len(q),np.nan)
    try:
        J=best.jac
        cov=np.linalg.pinv(J.T@J)*max(chi2/dof,1.0)
        sig_logpar=np.sqrt(np.maximum(np.diag(cov),0))
    except Exception:
        cov=None
    out=dict(params=p,ups=ups,chi2=chi2,chi2red=chi2/dof,
             rms=np.sqrt(np.mean((d[:,1]-vm)**2)),boundary=boundary,N=len(d),
             sig_logpar=sig_logpar)
    if model=='phase' and cov is not None:
        # log10 rho_c = 2 log10 vinf - 2 log10 R + const
        grad=np.zeros(len(q)); grad[0]=-2; grad[1]=2
        out['sig_logrho']=float(np.sqrt(max(grad@cov@grad,0)))
    else:
        out['sig_logrho']=np.nan
    return out

VARIANTS={
 'reference':      dict(ups='prior', cut=lambda d: d,              sigma=lambda d: d[:,2]),
 'ups_fixe':       dict(ups='fixed', cut=lambda d: d,              sigma=lambda d: d[:,2]),
 'ups_libre':      dict(ups='free',  cut=lambda d: d,              sigma=lambda d: d[:,2]),
 'sans_r1kpc':     dict(ups='prior', cut=lambda d: d[d[:,0]>=1.0], sigma=lambda d: d[:,2]),
 'sans_3premiers': dict(ups='prior', cut=lambda d: d[3:],          sigma=lambda d: d[:,2]),
 'plancher_5pc':   dict(ups='prior', cut=lambda d: d,              sigma=lambda d: np.sqrt(d[:,2]**2+(0.05*d[:,1])**2)),
}
MODELS=['phase','nfw','burkert']
results={}; rows=[]
for vname,vcfg in VARIANTS.items():
    for g in GALAXIES:
        d=vcfg['cut'](DATA[g]); sig=vcfg['sigma'](d)
        for m in MODELS:
            r=fit(d,sig,m,vcfg['ups']); results[(vname,g,m)]=r
            row=dict(variant=vname,galaxy=g,model=m,N=r['N'],chi2=r['chi2'],chi2red=r['chi2red'],
                     rms=r['rms'],ups=r['ups'],par1=r['params'][0],par2=r['params'][1],
                     Mb=META[g]['Mb'],Vflat=META[g]['Vflat'],SBeff=META[g]['SBeff'],
                     SBdisk=META[g]['SBdisk'],Rdisk=META[g]['Rdisk'],fgas=META[g]['fgas'],
                     sig_logrho=r['sig_logrho'],
                     boundary=';'.join(map(str,r['boundary'])))
            if m=='phase': row['rho_c']=r['params'][1]**2/(4*np.pi*G*r['params'][0]**2)/1e9
            if m=='burkert': row['rho_c']=r['params'][1]**2/(2*np.pi*G*r['params'][0]**2)/1e9
            rows.append(row)
with open(ROOT/'data/results/expansion_sparc.csv','w',newline='') as f:
    keys=['variant','galaxy','model','N','chi2','chi2red','rms','ups','par1','par2','rho_c',
          'Mb','Vflat','SBeff','SBdisk','Rdisk','fgas','sig_logrho','boundary']
    w=csv.DictWriter(f,fieldnames=keys,extrasaction='ignore'); w.writeheader(); w.writerows(rows)

def slope_jackknife(gals,Rvals):
    X=np.log10([META[g]['Mb'] for g in gals]); Y=np.log10(Rvals)
    slope,intercept=np.polyfit(X,Y,1); jack=[]
    for i in range(len(X)):
        m=np.ones(len(X),bool); m[i]=False
        jack.append(np.polyfit(X[m],Y[m],1)[0])
    jack=np.array(jack)
    se=np.sqrt((len(X)-1)*np.sum((jack-jack.mean())**2))
    resid=Y-(slope*X+intercept)
    return slope,se,np.std(resid,ddof=2)

def phase_arrays(vname,gals=GALAXIES):
    R=np.array([results[(vname,g,'phase')]['params'][0] for g in gals])
    vinf=np.array([results[(vname,g,'phase')]['params'][1] for g in gals])
    rho=vinf**2/(4*np.pi*G*R**2)/1e9
    return R,vinf,rho

print('\n=== SYNTHESE PAR VARIANTE (40 galaxies) ===')
for vname in VARIANTS:
    print(f"\n-- {vname} --")
    for m in MODELS:
        chi2=np.array([results[(vname,g,m)]['chi2'] for g in GALAXIES])
        chi2r=np.array([results[(vname,g,m)]['chi2red'] for g in GALAXIES])
        print(f"{m:8s} chi2_total={chi2.sum():9.1f} chi2red_median={np.median(chi2r):6.2f} "
              f"rms_median={np.median([results[(vname,g,m)]['rms'] for g in GALAXIES]):5.1f}")
    wins={m:0 for m in MODELS}
    for g in GALAXIES:
        wins[min(MODELS,key=lambda m: results[(vname,g,m)]['chi2'])]+=1
    d_nfw=np.array([results[(vname,g,'phase')]['chi2']-results[(vname,g,'nfw')]['chi2'] for g in GALAXIES])
    d_bur=np.array([results[(vname,g,'phase')]['chi2']-results[(vname,g,'burkert')]['chi2'] for g in GALAXIES])
    print(f"victoires meilleur des 3: {wins}")
    print(f"phase vs NFW: {np.sum(d_nfw<0)}/40, dchi2 median={np.median(d_nfw):.1f}, somme={d_nfw.sum():.1f}")
    print(f"phase vs Burkert: {np.sum(d_bur<0)}/40, dchi2 median={np.median(d_bur):.1f}, somme={d_bur.sum():.1f}")
    R,vinf,rho=phase_arrays(vname)
    sl,se,sd=slope_jackknife(GALAXIES,R)
    print(f"phase: pente={sl:.3f}+-{se:.3f} (ecart a 0: {sl/se:.1f} sigma, a 1/4: {(sl-0.25)/se:.1f}, a 1/2: {(sl-0.5)/se:.1f}), "
          f"residu pente={sd:.3f} dex, dispersion rho_c={np.std(np.log10(rho),ddof=1):.3f} dex, "
          f"rho_c median={np.median(rho):.4f} min={rho.min():.4f} max={rho.max():.4f}")

R,vinf,rho=phase_arrays('reference')
logrho=np.log10(rho)
print('\n=== REFERENCE: correlations log rho_c ===')
for name,vals in [('SBeff',[META[g]['SBeff'] for g in GALAXIES]),
                  ('SBdisk',[META[g]['SBdisk'] for g in GALAXIES]),
                  ('Mb',[META[g]['Mb'] for g in GALAXIES]),
                  ('Vflat',[META[g]['Vflat'] for g in GALAXIES]),
                  ('Rdisk',[META[g]['Rdisk'] for g in GALAXIES]),
                  ('fgas',[META[g]['fgas'] for g in GALAXIES]),
                  ('Rtheta',R),('vinf',vinf)]:
    x=np.log10(np.array(vals,dtype=float))
    pr=stats.pearsonr(x,logrho); sr=stats.spearmanr(x,logrho)
    sl=np.polyfit(x,logrho,1)[0]
    print(f"{name:7s} pente={sl:+.3f} Pearson r={pr[0]:+.3f} p={pr[1]:.2g}  Spearman={sr[0]:+.3f} p={sr[1]:.2g}")

# regression multiple logrho ~ logSBeff + logVflat
def ols(X,y,names):
    X1=np.column_stack([np.ones(len(y))]+X)
    beta,res,rank,sv=np.linalg.lstsq(X1,y,rcond=None)
    yhat=X1@beta; resid=y-yhat
    dof=len(y)-X1.shape[1]
    cov=np.linalg.pinv(X1.T@X1)*np.sum(resid**2)/dof
    se=np.sqrt(np.diag(cov))
    print('  intercept',round(beta[0],3),'+-',round(se[0],3))
    for n,b,s in zip(names,beta[1:],se[1:]):
        print(f"  {n}: {b:+.3f} +- {s:.3f}  t={b/s:.1f}")
    print(f"  dispersion residuelle={np.std(resid,ddof=X1.shape[1]):.3f} dex, R2={1-np.sum(resid**2)/np.sum((y-y.mean())**2):.3f}")
    return resid
print('\nRegression logrho ~ logSBeff:')
ols([np.log10([META[g]['SBeff'] for g in GALAXIES])],logrho,['logSBeff'])
print('Regression logrho ~ logSBeff + logVflat:')
ols([np.log10([META[g]['SBeff'] for g in GALAXIES]),
     np.log10([META[g]['Vflat'] for g in GALAXIES])],logrho,['logSBeff','logVflat'])
print('Regression logrho ~ logSBdisk + logVflat:')
ols([np.log10([META[g]['SBdisk'] for g in GALAXIES]),
     np.log10([META[g]['Vflat'] for g in GALAXIES])],logrho,['logSBdisk','logVflat'])
print('Regression logRtheta ~ logMb + logSBeff:')
ols([np.log10([META[g]['Mb'] for g in GALAXIES]),
     np.log10([META[g]['SBeff'] for g in GALAXIES])],np.log10(R),['logMb','logSBeff'])

print('\n=== Dispersion rho_c par sous-echantillon (reference sauf mention) ===')
sig=np.array([results[('reference',g,'phase')]['sig_logrho'] for g in GALAXIES])
print(f"sigma logrho median (profil)={np.nanmedian(sig):.3f} dex, moyenne quadratique={np.sqrt(np.nanmean(sig**2)):.3f}")
var_obs=np.var(logrho,ddof=1)
print(f"dispersion observee={np.sqrt(var_obs):.3f}, intrinseque approx={np.sqrt(max(var_obs-np.nanmean(sig**2),0)):.3f} dex")
# stabilite R entre variantes hors ups_fixe
stab=[]
for g in GALAXIES:
    Rs=np.array([results[(v,g,'phase')]['params'][0] for v in VARIANTS if v!='ups_fixe'])
    stab.append(Rs.max()/Rs.min())
stab=np.array(stab)
chi2rP=np.array([results[('reference',g,'phase')]['chi2red'] for g in GALAXIES])
subsets={
 'toutes':np.ones(40,bool),
 'R stable facteur<1.5':stab<1.5,
 'R stable facteur<1.25':stab<1.25,
 'chi2red phase<2':chi2rP<2,
 'chi2red phase<1.5':chi2rP<1.5,
 'SBeff<100':np.array([META[g]['SBeff']<100 for g in GALAXIES]),
 'SBeff>=100':np.array([META[g]['SBeff']>=100 for g in GALAXIES]),
 'Vflat<120':np.array([META[g]['Vflat']<120 for g in GALAXIES]),
 'Vflat>=120':np.array([META[g]['Vflat']>=120 for g in GALAXIES]),
 'fgas>0.3':np.array([META[g]['fgas']>0.3 for g in GALAXIES]),
}
for name,m in subsets.items():
    if m.sum()>3:
        sl,se,sd=slope_jackknife([g for g,mm in zip(GALAXIES,m) if mm],R[m])
        print(f"{name:22s} n={m.sum():2d} dispersion rho={np.std(logrho[m],ddof=1):.3f} dex "
              f"mediane rho={np.median(rho[m]):.4f} pente={sl:.3f}+-{se:.3f}")
Rf,vinff,rhof=phase_arrays('ups_fixe')
print(f"{'Ups fixe, toutes':22s} n=40 dispersion rho={np.std(np.log10(rhof),ddof=1):.3f} dex mediane={np.median(rhof):.4f}")

print('\n=== Pires ajustements phase reference ===')
order=np.argsort(-chi2rP)
for i in order[:10]:
    g=GALAXIES[i]
    print(f"{g:12s} chi2redP={chi2rP[i]:6.2f} chi2redNFW={results[('reference',g,'nfw')]['chi2red']:6.2f} "
          f"chi2redB={results[('reference',g,'burkert')]['chi2red']:6.2f} Rth={R[i]:.2f} vinf={vinf[i]:.0f} "
          f"rho={rho[i]:.4f} SBeff={META[g]['SBeff']:.0f} Ups={results[('reference',g,'phase')]['ups']:.2f}")
print('\nBornes atteintes reference:')
for g in GALAXIES:
    for m in MODELS:
        b=results[('reference',g,m)]['boundary']
        if b: print(g,m,b,results[('reference',g,m)]['params'])
print('\nUps reference phase: min',min(results[('reference',g,'phase')]['ups'] for g in GALAXIES),
      'max',max(results[('reference',g,'phase')]['ups'] for g in GALAXIES),
      'mediane',np.median([results[('reference',g,'phase')]['ups'] for g in GALAXIES]))
for m in MODELS:
    ups=np.array([results[('reference',g,m)]['ups'] for g in GALAXIES])
    print(m,'Ups hors [0.25,1.0]:',int(np.sum((ups<0.25)|(ups>1.0))),'/40, min',round(ups.min(),2),'max',round(ups.max(),2))

# Figure echelle
fig,axes=plt.subplots(1,2,figsize=(12,5.4))
Mb=np.array([META[g]['Mb'] for g in GALAXIES])
ax=axes[0]
sc=ax.scatter(Mb,R,c=np.log10([META[g]['SBeff'] for g in GALAXIES]),cmap='viridis',s=55,edgecolor='k',linewidth=0.4)
xx=np.logspace(np.log10(Mb.min()),np.log10(Mb.max()),50)
x0,y0=np.median(np.log10(Mb)),np.median(np.log10(R))
for slope,ls,lab in [(0,':','pente 0'),(0.25,'-','pente 1/4'),(0.5,'--','pente 1/2')]:
    ax.plot(xx,10**(y0+slope*(np.log10(xx)-x0)),ls=ls,color='#555555',lw=1.4,label=lab)
ax.set_xscale('log'); ax.set_yscale('log'); ax.grid(alpha=0.25,which='both')
ax.set_xlabel(r'$M_b$ ($10^9\,M_\odot$)'); ax.set_ylabel(r'$R_\theta$ (kpc)')
ax.set_title('Rayon de transition contre masse baryonique'); ax.legend(frameon=False)
fig.colorbar(sc,ax=ax,label=r'$\log_{10}$ SBeff')
ax=axes[1]
SB=np.array([META[g]['SBeff'] for g in GALAXIES])
sc=ax.scatter(SB,rho,c=np.log10(Mb),cmap='plasma',s=55,edgecolor='k',linewidth=0.4)
coef=np.polyfit(np.log10(SB),logrho,1)
xs=np.logspace(np.log10(SB.min()),np.log10(SB.max()),50)
ax.plot(xs,10**np.polyval(coef,np.log10(xs)),color='#c0392b',lw=1.8,
        label=f'ajustement pente {coef[0]:.2f}')
ax.axhline(np.median(rho),color='#555555',ls=':',label='médiane')
ax.set_xscale('log'); ax.set_yscale('log'); ax.grid(alpha=0.25,which='both')
ax.set_xlabel(r'SBeff ($L_\odot\,\mathrm{pc}^{-2}$)'); ax.set_ylabel(r'$\rho_c$ ($M_\odot\,\mathrm{pc}^{-3}$)')
ax.set_title(r'Densité de phase contre brillance de surface'); ax.legend(frameon=False)
fig.colorbar(sc,ax=ax,label=r'$\log_{10} M_b$')
fig.tight_layout(); fig.savefig(ROOT/'manuscript/figures/expansion_sparc_echelle.png',dpi=200,bbox_inches='tight')

# Figure dchi2 reference triee par Vflat (deja trie)
fig,ax=plt.subplots(figsize=(7.5,10))
y=np.arange(40)
d_nfw=np.array([results[('reference',g,'phase')]['chi2']-results[('reference',g,'nfw')]['chi2'] for g in GALAXIES])
d_bur=np.array([results[('reference',g,'phase')]['chi2']-results[('reference',g,'burkert')]['chi2'] for g in GALAXIES])
ax.barh(y-0.2,np.clip(d_nfw,-80,80),height=0.4,color='#c0392b',label='Phase moins NFW')
ax.barh(y+0.2,np.clip(d_bur,-80,80),height=0.4,color='#27864a',label='Phase moins Burkert')
ax.axvline(0,color='k',lw=1)
ax.set_yticks(y); ax.set_yticklabels(GALAXIES,fontsize=8); ax.invert_yaxis()
ax.set_xlabel(r'$\Delta\chi^2$ tronqué à $\pm80$ (négatif = phase meilleure)')
ax.set_title('Référence, 40 galaxies triées par Vflat croissant')
ax.grid(alpha=0.2,axis='x'); ax.legend(frameon=False)
fig.tight_layout(); fig.savefig(ROOT/'manuscript/figures/expansion_sparc_dchi2.png',dpi=200,bbox_inches='tight')
print('\nFichiers: expansion_sparc.csv, expansion_sparc_echelle.png, expansion_sparc_dchi2.png')
