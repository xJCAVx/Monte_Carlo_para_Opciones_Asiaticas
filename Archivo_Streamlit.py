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
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Introducción", "Problematica","Solución", "Implementación", "Conclusiones y Referencias"],
                                       width = "stretch")

# Introducción ------------------------------------------------------------------------------------------------------------------------------------------
with tab1:    
    st.subheader("Introducción")
    with st.container(border=True):
        st.subheader("Los Derivados")
        st.markdown(
            "Un **derivado** es un contrato financiero entre dos partes cuyo "
            "valor depende del precio de otro activo, llamado también "
            "activo subyacente (una acción, un bono, una divisa, etc.). "
            "Uno de los derivados más conocidos son las opciones **call**."
            
        )
    with st.container(border=True):
        st.subheader("Opciones Call")
        
        col1, col2 = st.columns([3.5, 3])
        with col1:
            st.markdown(
                        "Son derivados financieros que otorgan al comprador el derecho, pero no la obligación, "
                        "de comprar un activo subyacente en una fecha futura T (**vencimiento**) a un precio determinado K "
                        "(**Strike**). El pago (**payoff**) de una opción call al tiempo T se define como:"
            )
            st.latex(r'''\text{Payoff}_{call} = \max(S_T - K, 0)  = (S_T - K)^+''')
            st.markdown("donde $$S_T$$ es el precio del activo subyacente en el tiempo T")

        with col2:
            st.image("Payoff_Call.png", caption="Payoff Call", width=500)
            
    with st.container(border=True):
        st.subheader("Modelo del Subyacente")
        st.markdown(    
                    "Lo que se hace para calcular el precio de estos instrumentos es modelar el precio del activo subyacente $$S_t$$ "
                    "con un **movimiento browniano geometrico**. Considerando a $$r$$ como la tasa libre de riesgo, $$\\sigma$$ como "
                    "la volatilidad del activo subyacente y $$W_T$$ un movimiento browniano estandar. Tenemos la siguiente Ecuación Diferencial Estocástica:"
        )
        st.latex(r'''\mathrm{d}S_t = r\,S_t\,\mathrm{d}t + \sigma\,S_t\,\mathrm{d}W_t''')
        st.markdown("Cuya solución es:")
        st.latex(r'''S_t = S_0\exp\!\left[\left(r-\tfrac12\sigma^2\right)t + \sigma W_t\right]''')
        st.markdown(r"De modo que $$S_t $$ es **lognormal:**")        
        st.latex(r'''\ln S_t \sim \mathcal{N}\!\big(\ln S_0 + (r-\tfrac12\sigma^2)t,\ \sigma^2 t\big)''')

    with st.container(border=True):
        st.subheader("Principio de Valuación Neutral al Riesgo")
        st.markdown("El precio de la opción se obtiene por **valuación neutral al riesgo**:" 
                    "por ausencia de arbitraje (ganancias libres de riesgo), su precio es el valor presente de la esperanza de su payoff"
                    )
        st.latex(r'''C = e^{-rT}\,\mathbb{E}\!\left[(S_T-K)^+\right]''')
        
    with st.container(border=True):
            st.subheader("Black Scholes")
            st.markdown("Como $S_T$ es lognormal con distribución conocida, esa esperanza se integra en forma cerrada y se obtiene la famosa fórmula de Black–Scholes:")
            st.latex(r'''C = S_0\,\Phi(d_1) - K e^{-rT}\Phi(d_2)''')
            st.markdown("donde:")
            st.latex(r'''d_1 = \frac{\ln(S_0/K)+(r+\tfrac12\sigma^2)T}{\sigma\sqrt{T}},\quad d_2 = d_1 - \sigma\sqrt{T} \quad \text{ y donde } \Phi \text{ es la normal estándar acumulada}.''')
        
# Problemática ------------------------------------------------------------------------------------------------------------------------------------------
with tab2:
    st.subheader("Problemática")
    
    with st.container(border=True):
        
        st.subheader("No todos los derivados tienen fórmula cerrada")
        st.markdown("En la introducción vimos el caso afortunado: cuando el pago depende únicamente del precio final $S_T$, "  
                    "cuya distribución lognormal conocemos, la esperanza se integra y obtenemos una fórmula cerrada como Black–Scholes. Sin " 
                    "embargo, existe una amplia variedad de derivados cuyo payoff no admite una fórmula cerrada. Las **opciones asiáticas** son uno de esos casos.")
    
    with st.container(border=True):
        st.subheader()
    
        

# Metodología -------------------------------------------------------------------------------------------------------------------------------------------
with tab3:
    st.subheader("Metodología")

# Implementación ----------------------------------------------------------------------------------------------------------------------------------------
with tab4:
    st.header("Implementación")

# Conclusiones y referencias ----------------------------------------------------------------------------------------------------------------------------
with tab5:
    st.header("Conclusiones y referencias")





