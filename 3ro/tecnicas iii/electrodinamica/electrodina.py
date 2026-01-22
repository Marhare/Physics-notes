
import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline
from mi_toolbox.latex_tools import tabla_datos_con_incertidumbres, valor_pm
from mi_toolbox.graficos import figura, errorbar, linea
from mi_toolbox.incertidumbres import incertidumbres
import uncertainties.unumpy as unp
from mi_toolbox.ajustes import _Ajustes



archivo="guia.xlsx"
xl=pd.ExcelFile(archivo)
for sheet_name in xl.sheet_names:
    df = pd.read_excel(archivo, sheet_name=sheet_name)
    # Elimina espacios extra en los nombres de columnas
    df.columns = df.columns.str.strip()
    print(f"Hoja: {sheet_name} -> Columnas: {df.columns.tolist()}")
k=0
for sheet_name in xl.sheet_names[:4]:
    cd=pd.read_excel(archivo, sheet_name=sheet_name)
    
    x=cd["x' (cm)"]
    sx=0.05 
    sV=0.050
    V=cd["tensión (V)"]
    
    t1= tabla_datos_con_incertidumbres(["x (cm)","V (V)"],[x,V],[sx,sV], cifras=1)
    print(t1)
    ext=cd["extr"]
    l=len(x)-3 #18-3=15 lambdas. Nos saltamos el primer valor, por tanto 14 valores
    
    #Calculo de longitud de onda
    totalk=0
    for j in range(l-1):
        k0=2*(-x[j+1]+x[j+3])
        totalk+=k0
    lambda0=totalk/(l-1)
    slambda0=np.sqrt(8)/(l-1) * sx
    print(valor_pm(lambda0,slambda0,"cm",cifras=2))
    
    
    totalvmax=0
    totalvmin=0
    k2=0;k3=0
    for j in range(l+2):
        if ext[j]=="+":
            totalvmax+=V[j]
            k2+=1
        elif ext[j]=="-":
            totalvmin+=V[j]
            k3+=1
    
    Vmax=totalvmax/k2
    sVmax=sV/k2
    Vmin=totalvmin/k3
    sVmin=sV/k3
    print(Vmax, Vmin, sVmin)
    SWR=np.sqrt(Vmax/Vmin)
    
    sSWR=np.sqrt((1/2*1/(np.sqrt(Vmax*Vmin)))**2*sVmax**2+(1/2*np.sqrt(Vmax)/(Vmin**(3/2)))**2*sVmin**2)
    print(valor_pm(SWR,sSWR,cifras=4))
    
    p=CubicSpline(x,V)
    xp=np.linspace(min(x),max(x),1000)
    yp=p(xp)
    x_u = incertidumbres.u_desde_df(cd, "x' (cm)", None, sigma_defecto=sx)
    V_u = incertidumbres.u_desde_df(cd, "tensión (V)", None, sigma_defecto=sV)
    Vmax_u = incertidumbres.u(Vmax, sVmax)
    Vmin_u = incertidumbres.u(Vmin, sVmin)
    SWR_u = unp.sqrt(Vmax_u / Vmin_u)
    SWR_u_str = incertidumbres.valor_pm(SWR_u, cifras=2)
    print(f"SWR con incertidumbres: {SWR_u_str}")
    
    
    r_u=(Vmax_u - Vmin_u)/(Vmax_u + Vmin_u)
    r_u_str = incertidumbres.valor_pm(r_u, cifras=2)
    print(f"Coeficiente de reflexión con incertidumbres: {r_u_str}")
    
    
    fig, ax=figura(figsize=(6.0,3.6))
    linea(xp,yp,ax=ax,xlabel="Posición (cm)", ylabel="Tensión (V)", label="Interpolación Spline Cubic")
    errorbar(x, V, sy=sV, ax=ax, marker="o", label="Datos experimentales")
    plt.show()
    k+=1
    
hojas_2={"decaemento dos bocinas", "sin bocinas"}
for sheet_name in xl.sheet_names:
    if sheet_name not in hojas_2:
        continue

    df = pd.read_excel(archivo, sheet_name=sheet_name)
    df.columns = df.columns.str.strip()
    x = df["d (cm)"].to_numpy()[1:]
    V = df["V(V)"].to_numpy()[1:]
    sx=0.05
    sV=0.050
    t1= tabla_datos_con_incertidumbres(["d (cm)","V (V)"],[x,V],[sx,sV], cifras=1)
    print(t1)
    def p(x,a,d,e,f):
        return  a/(x**1)  + d+ e/x**2 + f/x**3
    ajuste=_Ajustes.ajuste_generico(p, x, V, sy=sV, p0=[0.5,0.1,0.1,0.1])
    a, d, e, f = ajuste["parametros"]
    print("Parámetros del ajuste:")
    print(valor_pm(a, ajuste["errores"][0], "cm^{-1}", cifras=2))
    #print(valor_pm(b, ajuste["errores"][1], "V", cifras=2))
    #print(valor_pm(c, ajuste["errores"][2], "cm^{-1}", cifras=2))
    print(valor_pm(d, ajuste["errores"][1], "V", cifras=2))
    print(valor_pm(e, ajuste["errores"][2], "V", cifras=2))
    print(valor_pm(f, ajuste["errores"][3], "V", cifras=2))
    xp=np.linspace(min(x),max(x),1000)
    yp=p(xp, a, d, e, f)
    fig, ax = figura(figsize=(6.0, 3.6))
    linea(xp, yp, ax=ax, xlabel="Distancia entre bocinas (cm)", ylabel="Tensión (V)", label="Ajuste")
    errorbar(x, V, sy=sV, ax=ax, marker="o", label="Datos experimentales")
    plt.show()
    
df = pd.read_excel(archivo, sheet_name="Hoja6")
df.columns = df.columns.str.strip()
x = df["Material"]
V = df["voltaje"].to_numpy()
sV = 0.050
t1 = tabla_datos_con_incertidumbres(["Material","V (V)"], [x,V], [0,0.050], cifras=1)

print("=== INICIO ===")
print(t1)
print("=== FIN ===")
Vmax=0.22
sVmax=0.05
Vmin=0.08
sVmin=0.05
SWR=np.sqrt(Vmax/Vmin)
sSWR=np.sqrt((1/2*1/(np.sqrt(Vmax*Vmin)))**2*sVmax**2+(1/2*np.sqrt(Vmax)/(Vmin**(3/2)))**2*sVmin**2)
print(valor_pm(SWR,sSWR,cifras=4))