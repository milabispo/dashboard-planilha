import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="INDD - Manufatura Digital 2026/2", layout="wide", initial_sidebar_state="collapsed")

COR_VERDE_ESCURO = "#1E4D2B"
COR_VERDE_OLIVA = "#93A342"
COR_VERDE_VAGO = "#B5C35B"
COR_BORDO = "#5A182B"
COR_CINZA_PINO = "#D9E0E6"

if "df_pinos" not in st.session_state:
    dados_iniciais = tuple((
        dict(PINO="GPIO13", FUNCAO="Reset do RFID", COMPONENTE="RFID RST", MODULO="RFID RC522", PROTOCOLO="Digital", TIPO_SINAL="Saída Digital", DIRECAO="Saída", STATUS="! Conflito", OBS="PINO 20 duplicado"),
        dict(PINO="GPIO17", FUNCAO="Eco ultrassônico", COMPONENTE="Radar Echo • HC-SR04", MODULO="Radar Ultrassônico", PROTOCOLO="UART", TIPO_SINAL="UART", DIRECAO="Entrada", STATUS="! Revisar", OBS="PINO 20 / função UART"),
        dict(PINO="GPIO27", FUNCAO="Controle de movimento", COMPONENTE="Ponte H 1N2", MODULO="Controle de Movimento", PROTOCOLO="Digital", TIPO_SINAL="Saída Digital", DIRECAO="Saída", STATUS="! Conflito", OBS="PINO 27 duplicado"),
        dict(PINO="GPIO16", FUNCAO="Disparo ultrassônico", COMPONENTE="Radar Trigler • HC-SR04", MODULO="Radar Ultrassônico", PROTOCOLO="UART", TIPO_SINAL="UART", DIRECAO="Saída", STATUS="! Revisar", OBS="PINO 27 / função UART"),
        dict(PINO="GPIO23", FUNCAO="RFID MOSI", COMPONENTE="Etiqueta de pino: SS", MODULO="RFID RC522", PROTOCOLO="SPI", TIPO_SINAL="SPI", DIRECAO="Saída", STATUS="! Revisar", OBS="Inversão de etiquetas"),
        dict(PINO="GPIO5",  FUNCAO="RFID SS", COMPONENTE="Etiqueta de pino: MOSI", MODULO="RFID RC522", PROTOCOLO="SPI", TIPO_SINAL="SPI", DIRECAO="Saída", STATUS="! Revisar", OBS="Inversão de etiquetas"),
        dict(PINO="GPIO34", FUNCAO="Entrada digital", COMPONENTE="Sensor industrial • GPI", MODULO="Sensores Industriais", PROTOCOLO="Digital", TIPO_SINAL="Entrada Digital", DIRECAO="Entrada", STATUS="● Em uso", OBS="Somente entrada"),
        dict(PINO="GPIO35", FUNCAO="Entrada digital", COMPONENTE="Sensor industrial • GPI", MODULO="Sensores Industriais", PROTOCOLO="Digital", TIPO_SINAL="Entrada Digital", DIRECAO="Entrada", STATUS="● Em uso", OBS="Somente entrada"),
        dict(PINO="GPIO2",  FUNCAO="Saída digital", COMPONENTE="LED • sinalização", MODULO="LEDs", PROTOCOLO="Digital", TIPO_SINAL="Saída Digital", DIRECAO="Saída", STATUS="! Revisar", OBS="Pino de strapping"),
        dict(PINO="GPIO12", FUNCAO="Saída digital", COMPONENTE="Controle de movimento", MODULO="Controle de Movimento", PROTOCOLO="Digital", TIPO_SINAL="Saída Digital", DIRECAO="Saída", STATUS="! Revisar", OBS="Validar nível no boot"),
        dict(PINO="GPIO18", FUNCAO="RFID SCK", COMPONENTE="RFID Clock", MODULO="RFID RC522", PROTOCOLO="SPI", TIPO_SINAL="Saída Digital", DIRECAO="Saída", STATUS="● Em uso", OBS="Clock SPI"),
        dict(PINO="GPIO19", FUNCAO="RFID MISO", COMPONENTE="RFID Data In", MODULO="RFID RC522", PROTOCOLO="SPI", TIPO_SINAL="Entrada Digital", DIRECAO="Entrada", STATUS="● Em uso", OBS="MISO SPI"),
        dict(PINO="GPIO21", FUNCAO="Barramento I2C SDA", COMPONENTE="Display / Expansor", MODULO="Outros", PROTOCOLO="I2C", TIPO_SINAL="I2C", DIRECAO="Bidirecional", STATUS="● Em uso", OBS="Pull-up externo"),
        dict(PINO="GPIO22", FUNCAO="Barramento I2C SCL", COMPONENTE="Display / Expansor", MODULO="Outros", PROTOCOLO="I2C", TIPO_SINAL="I2C", DIRECAO="Saída", STATUS="● Em uso", OBS="Clock I2C"),
        dict(PINO="GPIO25", FUNCAO="Controle PWM Motor A", COMPONENTE="Ponte H ENA", MODULO="Controle de Movimento", PROTOCOLO="PWM", TIPO_SINAL="PWM", DIRECAO="Saída", STATUS="● Em uso", OBS="Canal PWM 0"),
        dict(PINO="GPIO26", FUNCAO="Controle PWM Motor B", COMPONENTE="Ponte H ENB", MODULO="Controle de Movimento", PROTOCOLO="PWM", TIPO_SINAL="PWM", DIRECAO="Saída", STATUS="● Em uso", OBS="Canal PWM 1"),
        dict(PINO="GPIO4",  FUNCAO="LED Status Sistema", COMPONENTE="LED • Operação", MODULO="LEDs", PROTOCOLO="Digital", TIPO_SINAL="Saída Digital", DIRECAO="Saída", STATUS="● Em uso", OBS="Resistor 220R"),
        dict(PINO="GPIO32", FUNCAO="Reserva I2C / Aux", COMPONENTE="Expansão", MODULO="Outros", PROTOCOLO="I2C", TIPO_SINAL="I2C", DIRECAO="Bidirecional", STATUS="● Em uso", OBS="Disponível"),
        dict(PINO="GPIO33", FUNCAO="Acionamento Relé", COMPONENTE="Módulo Relé", MODULO="Outros", PROTOCOLO="Digital", TIPO_SINAL="Saída Digital", DIRECAO="Saída", STATUS="● Em uso", OBS="Ativo em nível alto"),
        dict(PINO="GPIO15", FUNCAO="Saída Auxiliar", COMPONENTE="Buzzer", MODULO="Outros", PROTOCOLO="Digital", TIPO_SINAL="Saída Digital", DIRECAO="Saída", STATUS="● Em uso", OBS="Strapping pin"),
        dict(PINO="3V3",    FUNCAO="Alimentação 3.3V", COMPONENTE="Barramento 3V3", MODULO="Alimentação Geral", PROTOCOLO="Alimentação", TIPO_SINAL="Alimentação/GND", DIRECAO="Saída", STATUS="● Em uso", OBS="Lógica sensores"),
        dict(PINO="5V",     FUNCAO="Alimentação 5V", COMPONENTE="Barramento VIN", MODULO="Alimentação Geral", PROTOCOLO="Alimentação", TIPO_SINAL="Alimentação/GND", DIRECAO="Entrada", STATUS="● Em uso", OBS="Fonte externa"),
        dict(PINO="GND",    FUNCAO="Referência Terra", COMPONENTE="GND Comum", MODULO="Alimentação Geral", PROTOCOLO="Alimentação", TIPO_SINAL="Alimentação/GND", DIRECAO="Comum", STATUS="● Em uso", OBS="Malha terra"),
        dict(PINO="GPIO14", FUNCAO="Não atribuído", COMPONENTE="Livre", MODULO="Vagos", PROTOCOLO="Digital", TIPO_SINAL="Vago", DIRECAO="-", STATUS="○ Vago", OBS="Pino livre"),
        dict(PINO="GPIO36", FUNCAO="Não atribuído (VP)", COMPONENTE="Livre", MODULO="Vagos", PROTOCOLO="Digital", TIPO_SINAL="Vago", DIRECAO="-", STATUS="○ Vago", OBS="Somente entrada")
    ))
    st.session_state.df_pinos = pd.DataFrame(dados_iniciais)

df = st.session_state.df_pinos
col_head_left, col_head_right = st.columns(tuple((2, 1.3)))
with col_head_left:
    st.caption(":green[**ENGENHARIA DE HARDWARE**] / LABORATÓRIO INDD")
    st.title("INDD - MANUFATURA DIGITAL 2026/2")
    st.write("Mapeamento de Hardware & Pinout • **ESP32 DevKit V1 (38 Pinos)**")
with col_head_right:
    m1, m2, m3 = st.columns(3)
    m1.metric("PROJETO", "Manufatura Digital")
    m2.metric("DATA", "01/12/2026")
    m3.metric("VERSÃO", "v1.0")
    b1, b2, b3 = st.columns(tuple((1.2, 1.3, 1.3)))
    b1.markdown(":green[**● ESP32 DevKit V1**]")
    add_btn = b2.button("+ Adicionar Pino", type="primary", use_container_width=True)
    csv = df.to_csv(index=False).encode("utf-8")
    b3.download_button("Exportar CSV", data=csv, file_name="mapeamento_esp32_indd.csv", mime="text/csv", use_container_width=True)
if "show_add" not in st.session_state:
    st.session_state.show_add = False
if add_btn:
    st.session_state.show_add = not st.session_state.show_add
if st.session_state.show_add:
    with st.expander("Cadastrar Novo Pino no Mapeamento", expanded=True):
        with st.form("novo_pino_form"):
            c1, c2, c3, c4 = st.columns(4)
            novo_pino = c1.text_input("Pino / GPIO", "GPIO39")
            nova_funcao = c2.text_input("Função", "Leitura Analógica")
            novo_comp = c3.text_input("Componente", "Sensor Temperatura")
            novo_mod = c4.selectbox("Módulo", df.get("MODULO").unique())
            c5, c6, c7, c8 = st.columns(4)
            novo_prot = c5.selectbox("Protocolo", tuple(("Digital", "PWM", "SPI", "I2C", "UART", "Alimentação")))
            novo_sinal = c6.selectbox("Tipo de Sinal", tuple(("Saída Digital", "Entrada Digital", "PWM", "SPI", "I2C", "UART", "Alimentação/GND")))
            nova_dir = c7.selectbox("Direção", tuple(("Entrada", "Saída", "Bidirecional")))
            novo_status = c8.selectbox("Status", tuple(("● Em uso", "! Revisar", "! Conflito", "○ Vago")))
            if st.form_submit_button("Salvar Pino"):
                novo_registro = pd.DataFrame(tuple((dict(PINO=novo_pino, FUNCAO=nova_funcao, COMPONENTE=novo_comp, MODULO=novo_mod, PROTOCOLO=novo_prot, TIPO_SINAL=novo_sinal, DIRECAO=nova_dir, STATUS=novo_status, OBS="Adicionado via dashboard"),)))
                st.session_state.df_pinos = pd.concat(tuple((df, novo_registro)), ignore_index=True)
                st.session_state.show_add = False
                st.rerun()

st.divider()
total_mapeados = len(df)
vagos = len(df.query("STATUS == '○ Vago'"))
em_uso = total_mapeados - vagos
taxa_ocupacao = int(round((em_uso / total_mapeados) * 100)) if total_mapeados > 0 else 0
conflitos = len(df.query("STATUS == '! Conflito'"))
alertas = len(df.query("STATUS in ('! Conflito', '! Revisar')"))

st.markdown("<style>div.stProgress > div > div > div > div { background-color: #1E4D2B; }</style>", unsafe_allow_html=True)
k1, k2, k3, k4 = st.columns(4)
with k1:
    with st.container(border=True, height=165):
        st.caption("Total de Pinos Mapeados")
        st.subheader(f"{total_mapeados}")
        st.caption("De 38 pinos físicos do ESP32")
with k2:
    with st.container(border=True, height=165):
        st.caption("Taxa de Ocupação")
        st.subheader(f"{em_uso} Em Uso / {vagos} Vagos")
        st.progress(taxa_ocupacao / 100)
        st.caption(f"{taxa_ocupacao}% dos pinos mapeados em uso")
with k3:
    with st.container(border=True, height=165):
        st.caption("Sinais e Protocolos")
        st.subheader("6 Categorias")
        st.markdown("**`Digital`  `PWM`  `SPI`  `I2C`  `UART`  `Alimentação`**")
with k4:
    with st.container(border=True, height=165):
        st.caption("Auditoria Técnica")
        st.subheader(f":red[{alertas} Alertas]")
        st.markdown(f":red[**● {conflitos} conflitos detectados**]")


st.subheader("Análise de recursos e pinout")
st.caption(f"Distribuição dos {total_mapeados} registros e referência visual do hardware.")
col_g1, col_g2, col_g3 = st.columns(tuple((1.15, 1.15, 1.2)))

with col_g1:
    with st.container(border=True):
        st.markdown("**Distribuição por Módulo / Shield**")
        st.caption(f"{total_mapeados} registros • 8 grupos funcionais")
        mod_counts = df.get("MODULO").value_counts()
        ordem_modulos = tuple(("Controle de Movimento", "RFID RC522", "Alimentação Geral", "Sensores Industriais", "Radar Ultrassônico", "LEDs", "Vagos", "Outros"))
        cores_modulos = tuple(("#1E4D2B", "#14361D", "#5A182B", "#2E6F40", "#1B3B22", "#6C8E4E", "#B5C35B", "#0F2916"))
        valores_mod = tuple((int(mod_counts.get(m, 0)) for m in ordem_modulos))
        fig_donut = go.Figure(data=tuple((go.Pie(labels=ordem_modulos, values=valores_mod, hole=0.68, marker=dict(colors=cores_modulos, line=dict(color="#FFFFFF", width=2)), textinfo="none", hoverinfo="label+value+percent"),)))
        fig_donut.update_layout(showlegend=False, margin=dict(t=5, b=5, l=5, r=5), height=210, paper_bgcolor="rgba(0,0,0,0)", annotations=tuple((dict(text=f"<b>{total_mapeados}</b><br>pinos mapeados", x=0.5, y=0.5, font_size=16, showarrow=False),)))
        st.plotly_chart(fig_donut, use_container_width=True, config=dict(displayModeBar=False))
        df_legenda = pd.DataFrame(dict(Módulo=ordem_modulos, Qtd=tuple((f"{v:02d}" for v in valores_mod)), Pct=tuple((f"{int(round((v / total_mapeados) * 100))}%" if total_mapeados > 0 else "0%" for v in valores_mod))))
        st.dataframe(df_legenda, hide_index=True, use_container_width=True, height=250)
with col_g2:
    with st.container(border=True):
        st.markdown("**Distribuição por Tipo de Sinal / Protocolo**")
        st.caption(f"{em_uso} em uso • {vagos} vagos não incluídos")
        sinal_counts = df.query("TIPO_SINAL != 'Vago'").get("TIPO_SINAL").value_counts()
        sinais_nomes = tuple(("PWM", "Entrada Digital", "UART", "I2C", "SPI", "Alimentação/GND", "Saída Digital"))
        sinais_cores = tuple((COR_VERDE_ESCURO, COR_VERDE_ESCURO, COR_VERDE_OLIVA, COR_VERDE_OLIVA, COR_VERDE_OLIVA, COR_BORDO, COR_VERDE_ESCURO))
        sinais_valores = tuple((int(sinal_counts.get(s, 0)) for s in sinais_nomes))
        max_val = max(sinais_valores) if len(sinais_valores) > 0 else 10
        fig_bar = go.Figure(go.Bar(x=sinais_valores, y=sinais_nomes, orientation="h", marker_color=sinais_cores, text=sinais_valores, textposition="outside"))
        fig_bar.update_layout(margin=dict(t=15, b=15, l=10, r=30), height=450, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", xaxis=dict(showgrid=False, showticklabels=False, range=tuple((0, max_val + 2))), yaxis=dict(showgrid=False, tickfont=dict(size=12)))
        st.plotly_chart(fig_bar, use_container_width=True, config=dict(displayModeBar=False))
        st.caption("Quantidade de pinos por tipo de sinal")

with col_g3:
    with st.container(border=True):
        st.markdown("**ESP32 DevKit V1 (38 Pinos)**")
        st.caption("Vista superior • Referência visual do hardware")
        pinos_esq = tuple((("01", "3V3", COR_BORDO), ("02", "EN", COR_CINZA_PINO), ("03", "VP / 36", COR_VERDE_VAGO), ("04", "VN / 39", COR_CINZA_PINO), ("05", "GPIO34", COR_VERDE_ESCURO), ("06", "GPIO35", COR_VERDE_ESCURO), ("07", "GPIO32", COR_VERDE_OLIVA), ("08", "GPIO33", COR_VERDE_ESCURO), ("09", "GPIO25", COR_VERDE_ESCURO), ("10", "GPIO26", COR_VERDE_ESCURO), ("11", "GPIO27", COR_BORDO), ("12", "GPIO14", COR_VERDE_VAGO), ("13", "GPIO12", COR_BORDO), ("14", "GND", COR_BORDO), ("15", "GPIO13", COR_BORDO), ("16", "SD2 / 9", COR_CINZA_PINO), ("17", "SD3 / 10", COR_CINZA_PINO), ("18", "CMD / 11", COR_CINZA_PINO), ("19", "5V", COR_BORDO)))
        pinos_dir = tuple((("38", "GND", COR_BORDO), ("37", "GPIO23", COR_VERDE_OLIVA), ("36", "GPIO22", COR_VERDE_OLIVA), ("35", "TX0 / 1", COR_CINZA_PINO), ("34", "RX0 / 3", COR_CINZA_PINO), ("33", "GPIO21", COR_VERDE_OLIVA), ("32", "GND", COR_BORDO), ("31", "GPIO19", COR_VERDE_OLIVA), ("30", "GPIO18", COR_VERDE_OLIVA), ("29", "GPIO5", COR_VERDE_OLIVA), ("28", "GPIO17", COR_VERDE_OLIVA), ("27", "GPIO16", COR_VERDE_OLIVA), ("26", "GPIO4", COR_VERDE_ESCURO), ("25", "GPIO0", COR_CINZA_PINO), ("24", "GPIO2", COR_BORDO), ("23", "GPIO15", COR_VERDE_ESCURO), ("22", "SD1 / 8", COR_CINZA_PINO), ("21", "SD0 / 7", COR_CINZA_PINO), ("20", "CLK / 6", COR_CINZA_PINO)))
        fig_esp = go.Figure()
        fig_esp.add_shape(type="rect", x0=3.3, y0=0.5, x1=6.7, y1=19.8, fillcolor="#1B3B22", line=dict(color="#122917", width=2))
        fig_esp.add_shape(type="rect", x0=3.7, y0=8.0, x1=6.3, y1=15.5, fillcolor="#F4F5F7", line=dict(color="#D9E0E6", width=1))
        fig_esp.add_shape(type="rect", x0=4.0, y0=16.5, x1=6.0, y1=18.8, line=dict(color=COR_VERDE_OLIVA, width=2))
        fig_esp.add_shape(type="rect", x0=4.4, y0=0.2, x1=5.6, y1=1.3, fillcolor="#E6E8EC", line=dict(color="#B0B7C0", width=1))
        fig_esp.add_annotation(x=5.0, y=12.5, text="<b>ESP32</b>", showarrow=False, font=dict(size=12, color="#1A1D1F"))
        fig_esp.add_annotation(x=5.0, y=11.0, text="WROOM-32", showarrow=False, font=dict(size=8, color="#6F767E"))
        fig_esp.add_annotation(x=5.0, y=9.2, text="2.4 GHz", showarrow=False, font=dict(size=8, color="#6F767E"))
        fig_esp.add_annotation(x=5.0, y=3.5, text="<b>INDD</b>", showarrow=False, font=dict(size=11, color=COR_VERDE_VAGO))
        xs, ys, cores_pts, textos_hover = list(), list(), list(), list()
        for idx, ((n_e, lbl_e, cor_e), (n_d, lbl_d, cor_d)) in enumerate(zip(pinos_esq, pinos_dir)):
            y_pos = 19 - idx
            xs.append(3.5); ys.append(y_pos); cores_pts.append(cor_e); textos_hover.append(f"Pino {n_e}: {lbl_e}")
            fig_esp.add_annotation(x=0.3, y=y_pos, text=n_e, showarrow=False, font=dict(size=9, color="#9AA1A9"))
            fig_esp.add_annotation(x=2.0, y=y_pos, text=f"<b>{lbl_e}</b>", showarrow=False, font=dict(size=9, color="#1A1D1F"))
            xs.append(6.5); ys.append(y_pos); cores_pts.append(cor_d); textos_hover.append(f"Pino {n_d}: {lbl_d}")
            fig_esp.add_annotation(x=8.0, y=y_pos, text=f"<b>{lbl_d}</b>", showarrow=False, font=dict(size=9, color="#1A1D1F"))
            fig_esp.add_annotation(x=9.7, y=y_pos, text=n_d, showarrow=False, font=dict(size=9, color="#9AA1A9"))
        fig_esp.add_trace(go.Scatter(x=xs, y=ys, mode="markers", marker=dict(symbol="square", size=9, color=cores_pts), text=textos_hover, hoverinfo="text"))
        fig_esp.update_layout(showlegend=False, margin=dict(t=5, b=5, l=5, r=5), height=430, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", xaxis=dict(visible=False, range=tuple((-0.2, 10.2))), yaxis=dict(visible=False, range=tuple((0, 20.3))))
        st.plotly_chart(fig_esp, use_container_width=True, config=dict(displayModeBar=False))
        st.caption("🟢 Digital   🟡 Comunicação   🔴 Alim. / alerta   ⚪ Vago")

h_tab1, h_tab2 = st.columns(tuple((6, 1)))
h_tab1.subheader("Mapeamento de pinos")
h_tab1.caption("Especificações, conexões e status de cada recurso do ESP32.")
h_tab2.markdown(f":green[**{total_mapeados} registros**]")

with st.container(border=True):
    f1, f2, f3 = st.columns(tuple((2.2, 1.3, 1.3)))
    busca = f1.text_input("Buscar", placeholder="Buscar GPIO, função ou componente...", label_visibility="collapsed")
    opcoes_funcao = tuple(("Todas as funções",)) + tuple(sorted(df.get("FUNCAO").unique().tolist()))
    opcoes_status = tuple(("Todos os status", "● Em uso", "○ Vago", "! Revisar", "! Conflito"))
    filtro_funcao = f2.selectbox("Funções", opcoes_funcao, label_visibility="collapsed")
    filtro_status = f3.selectbox("Status", opcoes_status, label_visibility="collapsed")
    df_filtrado = df.copy()
    if busca:
        mask = df_filtrado.get("PINO").str.contains(busca, case=False, na=False) | df_filtrado.get("FUNCAO").str.contains(busca, case=False, na=False) | df_filtrado.get("COMPONENTE").str.contains(busca, case=False, na=False)
        df_filtrado = df_filtrado.loc[mask]
    if filtro_funcao != "Todas as funções":
        df_filtrado = df_filtrado.query("FUNCAO == @filtro_funcao")
    if filtro_status != "Todos os status":
        df_filtrado = df_filtrado.query("STATUS == @filtro_status")
    def colorir_status(val):
        if "Conflito" in str(val): return "color: #5A182B; font-weight: bold;"
        if "Revisar" in str(val): return "color: #8A5A00; font-weight: bold;"
        if "Em uso" in str(val): return "color: #1E4D2B; font-weight: bold;"
        return "color: #6F767E;"
    def colorir_protocolo(val):
        if val in tuple(("UART", "SPI", "I2C", "PWM")): return "background-color: #E5EBA8; color: #4A5416; font-weight: bold;"
        return ""
    colunas_visiveis = tuple(("PINO", "FUNCAO", "COMPONENTE", "PROTOCOLO", "DIRECAO", "STATUS", "OBS"))
    df_exibir = df_filtrado.filter(items=colunas_visiveis).rename(columns=dict(PINO="PINO / GPIO", FUNCAO="FUNÇÃO", COMPONENTE="COMPONENTE / CONEXÃO", PROTOCOLO="PROTOCOLO", DIRECAO="DIREÇÃO", STATUS="STATUS", OBS="OBSERVAÇÕES"))
    styled_df = df_exibir.style.map(colorir_status, subset="STATUS").map(colorir_protocolo, subset="PROTOCOLO")

    st.dataframe(styled_df, hide_index=True, use_container_width=True, height=400)
    st.caption(f"Exibindo {len(df_filtrado)} de {total_mapeados} pinos mapeados")

r1, r2, r3 = st.columns(tuple((1.2, 2.5, 1)))
r1.caption("**INDD** / MANUFATURA DIGITAL")
r2.caption("Auditoria conforme dados informados • Validar pinagem da placa antes de energizar.")
r3.caption("ESP32 DevKit V1 • v1.0")
