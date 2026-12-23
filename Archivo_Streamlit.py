import streamlit as st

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
        st.markdown("El precio de la opción se obtiene por ***valuación neutral al riesgo***:" 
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
            st.subheader("")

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

# Conclusiones y referencias ----------------------------------------------------------------------------------------------------------------------------
with tab5:
    st.header("Conclusiones y referencias")





