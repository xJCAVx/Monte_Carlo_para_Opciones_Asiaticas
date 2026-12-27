import time
import pandas as pd
import streamlit as st
from Implementacion import (Promedio_Trayectorias, 
                            Precio_Call_Geometrica_Formula, 
                            Simular_Trayectorias, 
                            Call_Asiatica_MC, 
                            Graficar_Trayectorias, 
                            Calcular_Factor_de_Reducción)

# Configuración de la página
st.set_page_config(
    page_title="Asian Options - Monte Carlo",
    layout="wide"
)

# Titulo y descripción
st.markdown("""
    <h1 style="
        text-align:center;
        font-size:60px;
        margin-top:0px;
        padding-top:0px;
        font-family:'Segoe UI';
        color:#000000;
    ">
        Simulación Monte Carlo para 
        <br>
        Opciones Asiáticas
    </h1>
    <h2 style="
        text-align:center;
        font-size:25px;
        color:#A9A9A9;
        margin-top:0px;
        margin-bottom:3px;
        font-family:'Segoe UI';
    ">
        Proyecto de Simulación Estocástica - Josué Carlos Abad Villegas
    </h2>
""", unsafe_allow_html=True)

# Configuración de los tabs
st.markdown("""
    <style>
    /* Botón de cada pestaña */
    button[data-baseweb="tab"] {
        font-size: 25px !important;
        font-weight: 700 !important;
    }
    /* Texto (p) dentro de cada pestaña */
    button[data-baseweb="tab"] div[data-testid="stMarkdownContainer"] p {
        font-size: 25px !important;
        font-weight: 700 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Navegación
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Introducción", "Problemática","Solución y Metodología", "Implementación", "Conclusiones y Referencias"],
                                        width = "stretch")

# Introducción ------------------------------------------------------------------------------------------------------------------------------------------
with tab1:    
    st.subheader("Introducción")
    with st.container(border=True):
        st.subheader("Los Derivados")
        st.markdown(
            "Un ***derivado*** es un contrato financiero entre dos partes cuyo "
            "valor depende del precio de otro activo, llamado también "
            "activo subyacente (una acción, un bono, una divisa, etc.). "
            "Uno de los derivados más conocidos son las opciones ***call***."
            
        )
    with st.container(border=True):
        st.subheader("Opciones Call")
        
        col1, col2 = st.columns([3.5, 3])
        with col1:
            st.markdown(
                        "Son derivados financieros que otorgan al comprador el derecho, pero no la obligación, "
                        "de comprar un activo subyacente en una fecha futura T (***vencimiento***) a un precio determinado K "
                        "(***Strike***). El pago (***payoff***) de una opción call al tiempo T se define como:"
            )
            st.latex(r'''\text{Payoff}_{call} = \max(S_T - K, 0)  = (S_T - K)^+''')
            st.markdown("donde $$S_T$$ es el ***precio*** del activo subyacente en el tiempo T")

        with col2:
            st.image("Payoff_Call.png", caption="Payoff Call", width=500)
            
    with st.container(border=True):
        st.subheader("Modelo del Subyacente")
        st.markdown("Lo que se hace para calcular el precio de estos instrumentos es modelar el precio del activo subyacente $$S_t$$ "
                    "con un ***movimiento browniano geometrico***. Considerando a $$r$$ como la tasa libre de riesgo, $$\\sigma$$ como "
                    "la volatilidad del activo subyacente y $$W_t$$ un movimiento browniano estándar. Tenemos la siguiente Ecuación Diferencial Estocástica:")
        st.latex(r'''\mathrm{d}S_t = r\,S_t\,\mathrm{d}t + \sigma\,S_t\,\mathrm{d}W_t''')
        st.markdown("Cuya solución es:")
        st.latex(r'''S_t = S_0\exp\!\left[\left(r-\tfrac12\sigma^2\right)t + \sigma W_t\right]''')
        st.markdown(r"Y como $W_t\sim\mathcal{N}(0,t)$, se puede escribir también:")
        st.latex(r'''S_t = S_0\exp\!\left[\left(r-\tfrac12\sigma^2\right)t + \sigma\sqrt{t}\,Z\right],\qquad Z\sim\mathcal{N}(0,1).''')
        st.markdown(r"De modo que $$S_t $$ es **lognormal:**")        
        st.latex(r'''\ln S_t \sim \mathcal{N}\!\big(\ln S_0 + (r-\tfrac12\sigma^2)t,\ \sigma^2 t\big)''')

    with st.container(border=True):
        st.subheader("Principio de Valuación Neutral al Riesgo")
        st.markdown("El precio de la opción se obtiene por ***valuación neutral al riesgo***: " 
                    "por ausencia de arbitraje (ganancias libres de riesgo), su precio es el valor presente de la esperanza de su payoff")
        st.latex(r'''C = e^{-rT}\,\mathbb{E}\!\left[(S_T-K)^+\right]''')
                
    with st.container(border=True):
            st.subheader("Black Scholes")
            st.markdown("Como $S_T$ es lognormal con distribución conocida, esa esperanza se integra en forma cerrada y se obtiene la famosa fórmula de ***Black–Scholes***:")
            st.latex(r'''C = S_0\,\Phi(d_1) - K e^{-rT}\Phi(d_2)''')
            st.markdown("donde:")
            st.latex(r'''d_1 = \frac{\ln(S_0/K)+(r+\tfrac12\sigma^2)T}{\sigma\sqrt{T}},\quad d_2 = d_1 - \sigma\sqrt{T} \quad \text{ y donde } \Phi \text{ es la normal estándar acumulada}.''')
        
# Problemática ------------------------------------------------------------------------------------------------------------------------------------------
with tab2:
    st.subheader("Problemática")
    
    with st.container(border=True):
        
        st.subheader("No todos los derivados tienen fórmula cerrada")
        st.markdown("En la introducción vimos el caso afortunado: cuando el payoff depende únicamente del precio final $S_T$, "  
                    "cuya distribución lognormal conocemos, la esperanza se integra y obtenemos una fórmula cerrada como Black–Scholes. Sin " 
                    "embargo, existe una amplia variedad de derivados cuyo payoff no admite una fórmula cerrada. Las ***opciones asiáticas*** son uno de esos casos.")
    
    with st.container(border=True):
        st.subheader("Opciones asiáticas")
        st.markdown(r"Una ***opción asiática*** es un derivado cuyo payoff depende del promedio del precio del subyacente a "
                    "lo largo de la vida de la opción, y no solo de su valor final. Se define sobre un conjunto de "
                    r"fechas de monitoreo $t_1 < t_2 < \dots < t_n$. Para una call asiática de promedio aritmético y strike fijo, el payoff es:")
        st.latex(r'''\text{Payoff} = \left(\bar S_{\text{arit}} - K\right)^{+}, \qquad \bar S_{\text{arit}} = \frac{1}{n}\sum_{i=1}^{n} S_{t_i}''')
        
    with st.container(border=True):
        st.subheader("El problema")
        st.markdown("Aqui aparece la dificultad. El promedio aritmético es una suma de los precios $S_{t_i}$, y cada uno es lognormal. "
                    "Pero la suma de variables lognormales no es lognormal (de hecho, no tiene distribución conocida en forma cerrada). "
                    "A diferencia del caso de Black–Scholes, no podemos integrar analíticamente la esperanza del payoff. ***No existe una fórmula explícita para la asiática aritmética.***")

    with st.container(border=True):
        st.subheader("El caso donde sí se puede")
        st.markdown("Existe una variante que conserva la estructura: ***la opción asiática de promedio geométrico***, "
                    "que es la exponencial de un promedio de logaritmos:")
        st.latex(r'''\bar S_{\text{geo}} = \left(\prod_{i=1}^{n} S_{t_i}\right)^{\!1/n} = \exp\!\left(\frac{1}{n}\sum_{i=1}^{n} \ln S_{t_i}\right)''')
        st.markdown(r"Como cada $\ln S_{t_i}$ es normal, su promedio también lo es, y por lo tanto $\bar S_{\text{geo}}$ es lognormal. Esto hace que la geométrica sí tenga fórmula cerrada.")
        st.markdown("***Formula cerrada de la opción asiática geométrica***")
        st.markdown(r"Como $\ln \bar S_{\text{geo}}$ es normal, basta su media y su varianza para obtener una fórmula tipo Black–Scholes. Para fechas espaciadas de igual forma ($t_i = iT/n$):")
        st.latex(r'''m_G = \ln S_0 + \left(r - \tfrac{1}{2}\sigma^2\right)\bar t, \qquad v_G = \frac{\sigma^2\,T\,(n+1)(2n+1)}{6\,n^{2}}, \qquad \bar t = \frac{T(n+1)}{2n}''')
        st.markdown("El precio de la call asiática geométrica:")
        st.latex(r'''C_{\text{geo}} = e^{-rT}\left[\,e^{\,m_G + \frac{1}{2}v_G}\,\Phi(d_1) - K\,\Phi(d_2)\,\right], \qquad d_1 = \frac{m_G - \ln K + v_G}{\sqrt{v_G}}, \quad d_2 = d_1 - \sqrt{v_G}''')
        
        with st.expander("Demostración"):
            st.markdown("1. Considerando la solución de la EDE de la introducción")
            st.latex(r'''S_t = S_0\exp\!\left[\left(r-\tfrac12\sigma^2\right)t + \sigma W_t\right], \qquad W_t \sim \mathcal{N}(0,t)''')
            st.markdown("Tomando logaritmo:")
            st.latex(r'''\ln S_t = \ln S_0 + \left(r-\tfrac12\sigma^2\right)t + \sigma W_t''')
            st.markdown(r"Como $W_t \sim \mathcal{N}(0,t)$ $ \Rightarrow $ $\mathbb{E}[W_t]=0$ y $\text{Var}[W_t]=t.$  Entonces:")
            st.latex(r'''\mathbb{E}[\ln S_t] = \ln S_0 + \left(r-\tfrac12\sigma^2\right)t, \qquad \operatorname{Var}[\ln S_t] = \sigma^2 t''')
            st.markdown(r'''Además, para dos tiempos $s,t$, como $\operatorname{Cov}(W_s,W_t)=\min(s,t) \qquad \Rightarrow \qquad \operatorname{Cov}(\ln S_s,\ln S_t) = \sigma^2\min(s,t)$:''')
            st.markdown(r"2. Ahora, podemos notar que el logaritmo del promedio geométrico es el promedio de los logaritmos:")
            st.latex(r'''L := \ln \bar S_{\text{geo}} = \frac1n\sum_{i=1}^n \ln S_{t_i}.''')
            st.markdown(r"Cada $\ln S_{t_i}$ es normal, y una combinación lineal de normales conjuntas es normal, así que $L\sim\mathcal{N}(m_G,v_G)$. Donde:")
            st.markdown(r"Para fechas equiespaciadas $t_i = \frac{iT}n$, con $\sum_{i=1}^n i = \tfrac{n(n+1)}{2}$. Entonces $\bar t = \frac1n\sum_{i=1}^n t_i = \frac1n\sum_{i=1}^n\frac{iT}n = \frac{T(n+1)}{2n}$")
            st.latex(r'''\Rightarrow m_G = \mathbb{E}[L] = \frac1n\sum_{i=1}^n \mathbb{E}[\ln S_{t_i}] = \ln S_0 + \left(r-\tfrac12\sigma^2\right) \bar t''')
            st.latex(r'''v_G = \operatorname{Var}[L] = \frac{1}{n^2}\sum_{i=1}^n\sum_{j=1}^n \operatorname{Cov}(\ln S_{t_i},\ln S_{t_j}) = \frac{\sigma^2}{n^2}\sum_{i=1}^n\sum_{j=1}^n \min(t_i,t_j) = \frac{\sigma^2 T}{n^3}\sum_{i=1}^n\sum_{j=1}^n \min(i,j)''')
            st.markdown(r"Dado que $\sum_{i=1}^n\sum_{j=1}^n \min(i,j) = \frac{n(n+1)(2n+1)}{6}$")
            st.latex(r'''\Rightarrow v_G = \frac{\sigma^2 T}{n^3}\cdot\frac{n(n+1)(2n+1)}{6} = \frac{\sigma^2\,T\,(n+1)(2n+1)}{6\,n^2}''')
            st.markdown("3. Ya con esto podemos empezar a calcular el precio:")
            st.markdown(r"Con $\bar S_{\text{geo}} = e^{L}$ y $L\sim\mathcal{N}(m_G,v_G)$, el precio es:")
            st.latex(r'''C_{\text{geo}} = e^{-rT}\,\mathbb{E}\big[(e^{L}-K)^+\big]''')
            st.markdown(r"El payoff es positivo cuando $e^{L}>K$, es decir $L>\ln K$")
            st.latex(r'''\mathbb{E}[(e^{L}-K)^+] =  \mathbb{E}\!\left[e^L\,\mathbf{1}_{\{L>\ln K\}}\right] - \mathbb{E}\!\left[K\,\mathbf{1}_{\{L>\ln K\}}\right]''')
            st.markdown("Para poder calcular estas esperanzas, haremos uso del siguiente lema:")
            with st.expander("Lema"):
                st.markdown(r"Sea $Y\sim N(m,s^2)$. Entonces, para cualesquiera números reales $a$ y $b$:")
                st.latex(r'''\int_{b}^{\infty} e^{ay}\,\frac{1}{\sqrt{2\pi}\,s}\,e^{-\frac{(y-m)^2}{2s^2}}\,dy \;=\; e^{\,am+\frac12 a^2 s^2}\,\Phi(d), \qquad d=\frac{-b+m+as^2}{s}''')
                st.markdown(r"donde $\Phi$ es la función de distribución acumulada de una $N(0,1)$.")
            st.markdown(r"Para la primera parte, con $m=m_G$, $s=\sqrt{v_G}$, $a=1$ y $b=\ln K$.:")
            st.latex(r'''\mathbb{E}\!\left[e^L\,\mathbf{1}_{\{L>\ln K\}}\right] = \int_{\ln K}^{\infty} e^{1\cdot\ell}\,\frac{1}{\sqrt{2\pi}\sqrt{v_G}}\,e^{-\frac{(\ell-m_G)^2}{2v_{G}}}\,d\ell = e^{\,m_{G}+\frac12 v_G}\,\Phi(d_1), \qquad d_1=\frac{-\ln K+m_G+v_G}{\sqrt{v_G}}''')
            st.markdown("Para la segunda parte, solo cambiamos $a=0$:")
            st.latex(r'''\mathbb{E}\!\left[K\,\mathbf{1}_{\{L>\ln K\}}\right] = K\int_{\ln K}^{\infty} \frac{1}{\sqrt{2\pi}\sqrt{v_G}}\,e^{-\frac{(\ell-m_G)^2}{2v_G}}\,d\ell = K\Phi(d_2), \qquad d_2=\frac{-\ln K+m_G}{\sqrt{v_G}}=d_1-\sqrt{v_G}''')
            st.markdown("Al juntarlo todo, obtenemos la formula para la call asiatica geometrica:")
            st.latex(r'''\,C_{\text{geo}} = e^{-rT}\Big[\,e^{\,m_G+\frac12 v_G}\,\Phi(d_1) - K\,\Phi(d_2)\,\Big]\,''')

    with st.container(border=True):
        st.subheader("Aquí entra Monte Carlo")
        st.markdown("El precio sigue siendo una esperanza traida a valor presente (como en la introducción), pero ya no podemos calcularla con una fórmula. "
                    "La estimamos por simulación ***Monte Carlo***: generamos muchas trayectorias del subyacente, evaluamos el payoff en cada una y promediamos.")

# Metodología -------------------------------------------------------------------------------------------------------------------------------------------
with tab3:
    st.subheader("Solución y Metodología")
    
    with st.container(border=True):
        st.subheader("Estimación por Monte Carlo")
        st.markdown("La valuación neutral al riesgo nos dice que el precio de un derivado es el valor presente de la esperanza de su payoff. " 
                    "Como sabemos simular trayectorias del subyacente (con la solución exacta del GBM de la introducción), estimamos esa " 
                    "esperanza promediando los payoffs descontados sobre $M$ trayectorias independientes:")
        st.latex(r'''\widehat C_{arit} = \frac{1}{M}\sum_{j=1}^{M} e^{-rT}\left(\bar S_{arit}^{(j)} - K\right)^{+}''')
        st.markdown(r"Por la ley de los grandes números, $\widehat C_{arit}$ converge al precio verdadero cuando $M\to\infty$.")
    
    with st.container(border=True):
        st.subheader("Precisión del estimador")
        st.markdown("Por el teorema del límite central, el error se mide con el ***error estándar*** y permite un ***intervalo de confianza***:")
        st.latex(r'''\text{SE} = \frac{\widehat\sigma}{\sqrt{M}}, \qquad \text{IC}_{95\%} = \widehat C_{arit} \pm 1.96\,\frac{\widehat\sigma}{\sqrt{M}}''')
        st.markdown(r"donde $\widehat\sigma$ es la desviación muestral de los payoffs descontados.")
        
    with st.container(border=True):
            st.subheader("Pero ... ¿Cómo sabemos que el precio es correcto?")
            st.markdown("El Monte Carlo da un número con su intervalo de confianza, pero ¿cómo verificamos que la simulación es correcta? "
                        "Necesitamos un punto de referencia con solución exacta. Ese punto es la ***asiática geométrica***.")
            st.markdown("La **estrategia** es: ")
            st.markdown(r"Valuamos la asiática geométrica por Monte Carlo y verificamos que el precio cae dentro del intervalo de confianza alrededor de "
                        r"la fórmula cerrada $C_{\text{geo}}$. Si coinciden, confiamos en el simulador y pasamos a valuar la aritmética.")
            
    with st.container(border=True):
        st.subheader("Para mejorar la precisión: Reducción de Varianza")
        st.markdown(r"El método Monte Carlo converge lento (es de orden $O(M^{-1/2})$). Para lograr la misma precisión con muchas menos trayectorias usaremos dos técnicas:")
        st.markdown(r"- **Variables antitéticas**: por cada trayectoria generada con $Z\sim\mathcal{N}(0,1)$, se genera su reflejo con $-Z$. Como el payoff es monótono en la trayectoria," 
                    r" ambos están negativamente correlacionados y la varianza baja.")
        st.markdown(r"- **Variable de control**: usamos la geométrica (que si conocemos su precio exacto $C_{\text{geo}}$) como control de la aritmética. "
                    r"Para cada trayectoria $j$ definimos los payoffs descontados:")
        st.latex(r'''X^{(j)} = e^{-rT}\big(\bar S_{\text{arit}}^{(j)}-K\big)^+, \qquad Y^{(j)} = e^{-rT}\big(\bar S_{\text{geo}}^{(j)}-K\big)^+''')
        st.markdown("Entonces:")
        st.latex(r'''\widehat C_{\text{arit}}^{\,\text{CV}} = \bar X - c\big(\bar Y - C_{\text{geo}}\big), \qquad c^\star = \frac{\operatorname{Cov}(X,Y)}{\operatorname{Var}(Y)}''')
        st.markdown(r"Donde: $\bar X, \bar Y$ son los promedios muestrales de los payoffs descontados, $\mathbb{E}[Y] = C_{\text{geo}}$ y $\widehat C_{\text{arit}}^{\,\text{crudo}} = \bar X$")
        st.markdown(r"  Como el promedio aritmético y el geométrico casi coinciden, su correlación es altísima ($\rho \approx 0.99$), "
                    r"y por lo tanto la reducción de varianza es muy efectiva. De modo que la geométrica cumple una **doble función**: valida el motor y, como control, lo acelera. "
                    r"En la implementación mediremos cuánto reduce la varianza cada técnica.")

# Implementación ----------------------------------------------------------------------------------------------------------------------------------------
with tab4:
    st.header("Implementación")
    st.markdown("#### Características del Derivado")
    
    # Inicializando los valores
    if "S" not in st.session_state:
        
        # Para guardar las trayectorias 
        st.session_state.S = None
        
        # Para guardar los parametros con los que se construyeron las trayectorias
        st.session_state.parametros = None
        
    col_11, col_12, col_13, col_14, col_15 = st.columns(5)
    
    with col_11:
        S_0 = st.number_input("Precio inicial", min_value=1.0, max_value = 1000.0, value = 100.0, step=1.0)
    
    with col_12:
        K = st.number_input("Strike", min_value=1.0, max_value = 1000.0, value = 100.0, step=1.0)
        
    with col_13:
        r = st.number_input("Tasa libre de riesgo", min_value=0.0, max_value = 0.30, value = 0.05, step=0.01)
            
    with col_14:
        sigma = st.number_input("Volatilidad", min_value=0.01, max_value = 1.0, value = 0.20, step=0.01)
            
    with col_15:
        T = st.number_input("Vencimiento", min_value=0.25, max_value = 5.0, value = 1.0, step=0.25)
        
    col_21, col_22, col_23, col_24, col_25 = st.columns(5)
    
    with col_21:
        n = st.number_input("Número de fechas de monitoreo", min_value=1, max_value = 252, value = 12, step=1)
    
    with col_22:
        M = st.number_input("Número de simulaciones", min_value=1000, max_value = 100_000, value = 10_000, step=1_000)
    
    with col_24:
        st.space("small")
        Boton_simulaciones = st.button("Simular trayectorias", type="secondary", width="stretch")
        
    with col_25:
        st.space("small")
        Boton_precio = st.button("Calcular precio", type="primary", width="stretch")

    st.divider()

    # Generación y guardado de las trayectorias
    if Boton_simulaciones:
        t0 = time.perf_counter()
        st.session_state.S = Simular_Trayectorias(S_0, r, sigma, T, n, M) 
        st.session_state.t_sim = time.perf_counter() - t0
        st.session_state.parametros = dict(S_0=S_0, K=K, r=r, sigma=sigma, T=T, n=n, M=M)
        
    # Grafico de las trayectorias
    if st.session_state.S is not None:
        st.markdown("#### Trayectorias")
        st.plotly_chart(Graficar_Trayectorias(st.session_state.S, T, K, n), use_container_width=True)

    # Calculo del precio
    if Boton_precio:
        if st.session_state.S is None:
            st.warning("Primero simula las trayectorias.")
        else:
            p = st.session_state.parametros
            t0 = time.perf_counter()
            Precio_Arit_MC, SE_Arit_MC, IC_Arit_MC = Call_Asiatica_MC(st.session_state.S, p["K"], p["r"], p["sigma"], p["T"], p["n"], p["M"])
            t_MC_est = st.session_state.t_sim + (time.perf_counter() - t0)
            
            st.markdown("#### Resultados")
            
            col_31, col_32, col_33 = st.columns(3)
            
            with col_31:
                st.metric(label = "Precio Call Asiática Aritmética", value = f"{Precio_Arit_MC:.2f}", border = True)
                
            with col_32:
                st.metric(label = "Error EstÁndar", value = f"{SE_Arit_MC:.2f}", border = True)
                
            with col_33:
                st.metric(label = "Intervalo de Confianza al 95%",value = f"({IC_Arit_MC[0]:.2f}, {IC_Arit_MC[1]:.2f})", border = True)
        
            st.divider()
            
            st.markdown("#### Validación")
            Precio_Geo_MC, SE_Geo_MC, IC_Geo_MC = Call_Asiatica_MC(st.session_state.S, p["K"], p["r"], p["sigma"], p["T"], p["n"], p["M"],Tipo_Promedio = "Geométrico")
            Precio_Geo_Formula = Precio_Call_Geometrica_Formula(p["S_0"], p["K"], p["r"], p["sigma"], p["T"], p["n"])
            
            col_41, col_42, col_43 = st.columns(3)
            
            with col_41:
                st.metric(label = "Precio Call Asiática Geométrica Monte Carlo", value = f"{Precio_Geo_MC:.2f}", border = True)
                
            with col_42:
                st.metric(label = "Precio Call Asiática Geométrica Formula Cerrada", value = f"{Precio_Geo_Formula:.2f}", border = True)
                            
            with col_43:
                st.metric(label = "Intervalo de Confianza al 95%", value = f"({IC_Geo_MC[0]:.2f}, {IC_Geo_MC[1]:.2f})", border = True)                    
            
            if IC_Geo_MC[0] <= Precio_Geo_Formula <= IC_Geo_MC[1]:
                st.success("La fórmula cerrada cae dentro del Intervalo de Confianza del Monte Carlo. El motor es correcto.")
            else:
                st.error("La fórmula cerrada queda fuera del Intervalo de Confianza. Revisa la convención de fechas o la fórmula.")
        
            st.divider()
                    
            st.markdown("#### Comparación de Técnicas")
            
            # Simulación con variables antiteticas
            t0 = time.perf_counter()            
            S_antitetico = Simular_Trayectorias(p["S_0"], p["r"], p["sigma"], p["T"], p["n"], p["M"], Reducción_Varianza = "Antitético")
            Precio_Arit_MC_Antitetico, SE_Arit_MC_Antitetico, IC_Arit_MC_Antitetico = Call_Asiatica_MC(S_antitetico, p["K"], p["r"], p["sigma"], p["T"], p["n"], p["M"], Tipo_Promedio = "Aritmético", Reducción_Varianza = "Antitético")
            t_MC_ant = time.perf_counter() - t0
            
            # Simulación con variable control
            t0 = time.perf_counter()
            Precio_Arit_MC_VariableC, SE_Arit_MC_VariableC, IC_Arit_MC_VariableC = Call_Asiatica_MC(st.session_state.S, p["K"], p["r"], p["sigma"], p["T"], p["n"], p["M"], Reducción_Varianza="Variable Control")
            t_MC_vc = st.session_state.t_sim + (time.perf_counter() - t0)

            # Calculo de Factor de Reducción
            FR_estandar_antitetico, FR_estandar_variablec = Calcular_Factor_de_Reducción(SE_Arit_MC, SE_Arit_MC_Antitetico, SE_Arit_MC_VariableC)
            
            # Eficiencia de los metodos
            Ef_antitetico = FR_estandar_antitetico * (t_MC_est / t_MC_ant)
            Ef_variablec  = FR_estandar_variablec  * (t_MC_est / t_MC_vc)
            
            # Información comparativa
            datos = {
                    "Método Monte Carlo": ["Estándar", "Variables Antitéticas", "Variable Control"],
                    "Precio": [Precio_Arit_MC, Precio_Arit_MC_Antitetico,Precio_Arit_MC_VariableC],
                    "Error estándar": [SE_Arit_MC, SE_Arit_MC_Antitetico,SE_Arit_MC_VariableC],
                    "Factor de Reducción":[1,FR_estandar_antitetico,FR_estandar_variablec],
                    "Tiempo (s)": [t_MC_est, t_MC_ant, t_MC_vc],
                    "Eficiencia": [1, Ef_antitetico, Ef_variablec]
                }
            df = pd.DataFrame(datos)
            st.dataframe(df, hide_index = True)
            
            with st.expander("Factor de Reducción"):
                st.markdown("Cuántas veces disminuye la varianza respecto al estandar, a igual número de trayectorias. Se lee: el metodo tiene ~ veces menos varianza que el estandar.")
                st.latex(r'''\text{FR} = \frac{\text{SE}_{\text{crudo}}^2}{\text{SE}_{\text{téc}}^2}''')
                
            with st.expander("Eficiencia"):
                st.markdown("La reducción de varianza ya descontando el costo en tiempo. Se lee: para alcanzar la misma precisión, el estandar necesitaría ~ veces más cómputo que el método")
                st.latex(r'''\text{Eficiencia} = \text{FR} \times \frac{t_{\text{estandar}}}{t_{\text{método}}}''')
                
        
# Conclusiones y referencias ----------------------------------------------------------------------------------------------------------------------------
with tab5:
    st.header("Conclusiones")
    st.markdown("- **Objetivo cumplido:** Valuamos una call asiática aritmética (que no tiene fórmula cerrada) por simulación Monte Carlo. "
                "Donde los métodos analíticos se detienen, el Monte Carlo ofrece una alternativa flexible, pues solo requiere poder simular "
                "trayectorias del subyacente y promediar el payoff traído a valor presente.")
    st.markdown("- **Validación del motor:** El precio Monte Carlo de la asiática geométrica cayó dentro del intervalo de confianza alrededor "
                "de su fórmula cerrada, lo que da confianza en que el motor de simulación es correcto.")
    st.markdown("- **Reducción de varianza:** El Monte Carlo crudo converge con lentitud, y reducir su error exige un crecimiento desproporcionado "
                "del número de simulaciones. Las técnicas de reducción de varianza ayudaron a atacar ese problema. Las variables antitéticas aportan una mejora "
                "modesta, mientras que la variable de control produce una mejora de gran magnitud cuando se dispone de una "
                "cantidad correlacionada con el pago y de valor esperado conocido. En este caso, la asiática geométrica cumplió ese papel casi a la perfección")
    st.markdown("En conjunto, en este proyecto logramos ilustrar por qué la simulación estocástica es una herramienta fundamental en finanzas cuantitativas: " 
                "su utilidad crece justamente en los problemas donde las fórmulas cerradas no alcanzan, y su eficiencia puede mejorarse de manera "
                "sustancial sin sacrificar exactitud.")


    st.header("Referencias")
    st.write("- Kemna, A. G. Z., & Vorst, A. C. F. (1990). A pricing method for options based on average asset values. Journal of Banking & Finance, 14(1), 113–129.")
    st.write("- Glasserman, P. (2003). Monte Carlo Methods in Financial Engineering. Springer.")
    st.write("- Haug, E. G. (2007). The Complete Guide to Option Pricing Formulas (2nd ed.). McGraw-Hill.")
    st.write("- Hull, J. C. (2022). Options, Futures, and Other Derivatives (11th ed.). Pearson.")
    