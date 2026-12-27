import pandas as pd
import numpy as np
from scipy.stats import norm
import plotly.graph_objects as go
import plotly.express as px


def Promedio_Trayectorias(S, Tipo_Promedio):
    """
    Función que calcula el promedio de las trayectorias simuladas
    Puede ser aritmético o geométrico
    """
    
    # Promedio aritmético
    if Tipo_Promedio == "Aritmético":
        return np.mean(S[:, 1:], axis=1)
    
    # Promedio geométrico
    elif Tipo_Promedio == "Geométrico":
        return np.exp(np.mean(np.log(S[:, 1:]), axis=1))


def Precio_Call_Geometrica_Formula(S_0, K, r, sigma, T, n):
    """
    Función que calcula el precio de una opción call asiática geométrica usando la fórmula cerrada
    """
    
    # Promedio de los tiempos de observación
    t_ = (T*(n+1))/(2*n)
    
    # Media del logaritmo del promedio geométrico
    m_G = np.log(S_0) + (r - 1/2 * sigma**2) * t_  
    
    # Varianza del logaritmo del promedio geométrico
    v_G = (sigma**2 * T * (n + 1) * (2*n + 1)) / (6 * n**2)
    
    # Calculo de d1 y d2 
    d1 = (m_G - np.log(K) + v_G) / np.sqrt(v_G)
    d2 = d1 - np.sqrt(v_G) 
    
    # Precio de la opción call asiática geométrica
    return np.exp(-r * T) * (np.exp(m_G + 1/2 * v_G) * norm.cdf(d1) - K * norm.cdf(d2))


def Simular_Trayectorias(S_0, r, sigma, T, n , M, Reducción_Varianza = "Estandar"):
    """
    Simulación de las trayectorias de un activo subyacente suponiendo 
    que estas sigan un movimiento browniano geométrico
    """
        
    # Tamaño del paso de tiempo
    t_i = T/n

    # Generamos una matriz de ceros para almacenar las trayectorias simuladas de tamaño (M, n + 1)
    S = np.zeros((M, n + 1))
    S[:, 0] = S_0
    
    # Simulación trayectorias con variables antiteticas
    if Reducción_Varianza == "Antitético":
    
        # Generamos una matriz de números aleatorios normales estándar de tamaño (M/2, n)
        Z = np.random.normal(size=(M//2, n))

        # Generamos las trayectorias antiteticas
        for i in range(1, n + 1):
            S[:int(M/2), i] = S[:int(M/2), i - 1] * np.exp((r - 1/2 * sigma ** 2) * t_i + sigma * np.sqrt(t_i) * Z[:, i - 1])
            S[int(M/2):, i] = S[int(M/2):, i - 1] * np.exp((r - 1/2 * sigma ** 2) * t_i + sigma * np.sqrt(t_i) * -Z[:, i - 1])    

    # Simulación trayectorias (MC estandar y MC variable control)
    else:
        
        # Generamos una matriz de números aleatorios normales estándar de tamaño (M, n)
        Z = np.random.normal(size=(M, n)) 
            
        # Simulación de trayectorias del activo subyacente
        for i in range(1, n + 1):
            S[:, i] = S[:, i - 1] * np.exp((r - 1/2 * sigma ** 2) * t_i + sigma * np.sqrt(t_i) * Z[:, i - 1])
            
    return S


def Call_Asiatica_MC(S, K, r, sigma, T, n , M, Tipo_Promedio = "Aritmético", Reducción_Varianza = "Estandar"):
    """
    Función que calcula:
    - Precio de una Opción Call Asiatica (aritmetica o geometrica) mediante Monte Carlo (estandar, variables antiteticas o variable control)
    - Error Estandar del estimador MC
    - Intervalo de Confianza del estimador MC
    """
        
    # MC Estandar
    if Reducción_Varianza == "Estandar":
        
        # Promedio de la trayectoria
        Promedio_S = Promedio_Trayectorias(S, Tipo_Promedio)

        # Calculamos cada payoff y lo traemos a valor presente
        Valor_Presente_Payoffs = np.exp(-r * T) * np.maximum(Promedio_S - K, 0)

        # Precio - Promedio estandar
        Precio = np.mean(Valor_Presente_Payoffs)

        # Error estandar del estimador
        Error_Estandar = np.std(Valor_Presente_Payoffs, ddof=1) / np.sqrt(M)

    elif Reducción_Varianza == "Antitético":
        
        # Promedio de la trayectoria
        Promedio_S = Promedio_Trayectorias(S, Tipo_Promedio)
        
        # Calculamos cada payoff y lo traemos a valor presente
        Valor_Presente_Payoffs = np.exp(-r * T) * np.maximum(Promedio_S - K, 0)
        
        # Suma Pares
        Pares = (Valor_Presente_Payoffs[:M // 2] + Valor_Presente_Payoffs[M // 2:]) / 2
        
        # Precio - Promedio antitetico
        Precio = np.mean(Pares)

        # Error estandar del estimador
        Error_Estandar = np.std(Pares, ddof=1) / np.sqrt(M // 2)

    # Variable Control
    else:
        
        # Promedio de las trayectorias
        Promedio_S_aritmetico = Promedio_Trayectorias(S, "Aritmético")
        Promedio_S_geometrico = Promedio_Trayectorias(S, "Geométrico")
        
        # Payoffs a valores presente: X para la aritmetica, Y para la geometrica
        X = np.exp(-r * T) * np.maximum(Promedio_S_aritmetico - K, 0)
        Y = np.exp(-r * T) * np.maximum(Promedio_S_geometrico - K, 0)

        # Media exacta del control (fórmula cerrada)
        S_0 = S[0, 0]
        C_geo = Precio_Call_Geometrica_Formula(S_0, K, r, sigma, T, n)

        # Coeficiente óptimo
        cov = np.cov(X, Y, ddof=1)
        var_Y = cov[1, 1]
        c = cov[0, 1] / var_Y if var_Y > 0 else 0.0
        
        # Estimador con control
        X_cv = X - c * (Y - C_geo)
        Precio = np.mean(X_cv)
        
        # Error estandar del estimador
        Error_Estandar = np.std(X_cv, ddof=1) / np.sqrt(M)

    # Intervalo de confianza del estimador (igual para los 3)
    Intervalo_Confianza_95 = [Precio - 1.96 * Error_Estandar, Precio + 1.96 * Error_Estandar]

    return Precio, Error_Estandar, Intervalo_Confianza_95


def Graficar_Trayectorias(S, T, K, n):
    """
    Grafica las primeras 100 trayectorias simuladas del subyacente
    """

    # Primeras 100 trayectorias
    S = S[:100]

    # Eje x: índice de la fecha de monitoreo (0, 1, ..., n)
    x_idx = np.arange(n + 1)

    # Color de las trayectorias
    color_linea = "#4C78A8"

    fig = go.Figure()

    # Trayectorias
    for j in range(len(S)):
        fig.add_trace(go.Scatter(
            x=x_idx,
            y=S[j],
            mode="lines",
            line=dict(color=color_linea, width=1),
            opacity=0.30,
            showlegend=False,
            hoverinfo="skip",
        ))

    # Strike
    fig.add_hline(
        y=K,
        line=dict(color="black", width=2, dash="dot"),
        annotation_text=f"<b>Strike K = {K}</b>",
        annotation_position="top right",
    )

    # Fechas de monitoreo
    for i in range(1, n + 1):
        fig.add_vline(
            x=i,
            line=dict(color="gray", width=1, dash="dot"),
            opacity=0.25,
        )

    # Ticks en las fechas de monitoreo
    fig.update_xaxes(
        tickmode="array",
        tickvals=list(range(n + 1)),
        ticktext=[f"S<sub>{i}</sub>" for i in range(n + 1)],
        range=[-0.3, n + 0.3],
    )

    # Configuración general
    fig.update_layout(
        title=dict(
            text="Trayectorias simuladas del precio del subyacente (Primeras 100)",
            x=0.5, xanchor="center",
        ),
        xaxis_title="Tiempo (fechas de monitoreo)",
        yaxis_title="Precio del subyacente",
        template="plotly_white",
        height=500,
        margin=dict(l=60, r=55, t=70, b=60),
    )

    return fig


def Calcular_Factor_de_Reducción(SE_Referencia, SE_Antitetico, SE_VariableC):
    """
    Función que calcula los Factores de Reducción de los otros dos metodos
    """
    
    FR_estandar_antitetico = (SE_Referencia / SE_Antitetico ) ** 2
    FR_estandar_variablec = (SE_Referencia / SE_VariableC ) ** 2
    
    return FR_estandar_antitetico, FR_estandar_variablec
