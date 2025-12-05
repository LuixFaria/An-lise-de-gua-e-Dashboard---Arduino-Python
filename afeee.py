import streamlit as st    #hospedagem do dashboard
import pandas as pd        #Manipulação e tratamento dos datasets
import numpy as np         #biblioteca matematica para calculos
import plotly.express as px   #Biblioteca para a criação dos gráficos
import pymysql                #Conector do sql
import glob
import os

# --------------------
# CONEXÃO
# --------------------
conexao = pymysql.connect(
   host="localhost",
   user="root",
   password="",
   database="db_agua",
)

query = "SELECT * FROM amostra"
df_amostra = pd.read_sql(query, con=conexao)

query = "SELECT * FROM ponto_coleta"
df_ponto = pd.read_sql(query, con=conexao)

conexao.close()

# --------------------
# PRÉ-PROCESSAMENTO
# --------------------

# unir tabelas
df = df_amostra.merge(df_ponto, on="ID_Ponto", how="left")

# padronizar nomes
df.columns = [c.strip() for c in df.columns]

# conversões
num_map = {
    "Turbidez": ["Turbidez", "turbidez"],
    "PH": ["PH_Sensor", "PH_Fita", "ph"],
    "Umidade": ["Umidade"],
    "Temperatura": ["Temperatura_Coleta", "Temperatura_Sensor"],
    "Volts": ["Volts", "volts", "Volts_Sensor"]
}
for std, variants in num_map.items():
    for v in variants:
        if v in df.columns:
            df[std] = pd.to_numeric(df[v], errors="coerce") #garante que, independentemente do nome original da coluna sempre terá uma coluna numérica padronizada
            break
    if std not in df.columns:
        df[std] = np.nan

# qualidade com turbidez <= 15
def quality_flag(ph, turb):
    if pd.isna(ph) and pd.isna(turb):
        return "Sem dados"
    ok_ph = (not pd.isna(ph)) and (6.5 <= ph <= 8.5)
    ok_turb = (not pd.isna(turb)) and (turb <= 50)          #coluna de qualidade (Bom, ruim)
    if ok_ph and ok_turb: return "Boa"
    if (not ok_ph) and (not ok_turb): return "Ruim (PH+Turbidez)"
    if not ok_ph: return "Ruim (PH)"
    if not ok_turb: return "Ruim (Turbidez)"
    return "Indeterminado"

df["Qualidade"] = df.apply(lambda r: quality_flag(r["PH"], r["Turbidez"]), axis=1)

# --------------------
# STREAMLIT CONFIG
# --------------------
st.set_page_config(layout="wide", page_title="Dashboard Água - Grupo 5")

st.title("Dashboard - Amostras de Água (MySQL)")
st.write("Dados carregados diretamente do banco db_agua.")

# --------------------
# SIDEBAR FILTROS
# --------------------
st.sidebar.header("Filtros")

pontos = ["Todos"] + sorted(df["Nome_Ponto"].dropna().unique().tolist())
ponto_sel = st.sidebar.selectbox("Ponto de coleta", pontos)

# filtros numéricos
if df["PH"].notna().any():
    ph_min, ph_max = float(df["PH"].min()), float(df["PH"].max())
    ph_slider = st.sidebar.slider("Faixa de pH", ph_min, ph_max, (ph_min, ph_max))     #Sliders de PH e Turbidez
else:
    ph_slider = None

if df["Turbidez"].notna().any():
    t_min, t_max = float(df["Turbidez"].min()), float(df["Turbidez"].max())
    turb_slider = st.sidebar.slider("Faixa de Turbidez", t_min, t_max, (t_min, t_max))
else:
    turb_slider = None

# aplicar filtros
df_v = df.copy()

if ponto_sel != "Todos":
    df_v = df_v[df_v["Nome_Ponto"] == ponto_sel]

if ph_slider:
    df_v = df_v[(df_v["PH"] >= ph_slider[0]) & (df_v["PH"] <= ph_slider[1])]             #aplica o filtro na pagina

if turb_slider:
    df_v = df_v[(df_v["Turbidez"] >= turb_slider[0]) & (df_v["Turbidez"] <= turb_slider[1])]
# --------------------
# TABELA VOLTS + DESCRIÇÃO
# --------------------
st.markdown("---")
st.subheader("⚡Tabela de Tensão + Descrição do local")

st.markdown(
    """
    Esta tabela apresenta os valores de tensão (Volts) lidos pelo multimetro em campo, juntamente com a descrição associada a cada amostra. Foram incluídas apenas as leituras de tensão válidas, compreendidas no intervalo entre 0 e 9 Volts.
    """
)

if "Volts_Sensor" in df_v.columns and "Descricao" in df_v.columns:

    # Filtrar: somente valores entre 0 e 9 (excluindo 0)
    df_volts = df_v[(df_v["Volts_Sensor"] > 0) & (df_v["Volts_Sensor"] <= 9)]

    # manter apenas Volts + Descrição
    df_volts = df_volts[["Volts_Sensor", "Descricao"]].reset_index(drop=True)

    st.dataframe(df_volts, use_container_width=True)

    # botão de download
    csv_v = df_volts.to_csv(index=False).encode("utf-8")
    st.download_button("Baixar CSV (Volts_Sensor + Descrição)", csv_v,
                       file_name="volts_descricao.csv", mime="text/csv")

else:
    st.info("Colunas 'Volts' e 'Descricao' não encontradas.")
# --------------------
# GRÁFICOS
# --------------------

    
col1, col2 = st.columns(2)
col3, col4 = st.columns(2)

# --------------------
# TABELA DE CÁLCULOS QUÍMICOS
# --------------------

# Criar as novas colunas diretamente em df_v (se houver dados de PH)
if df_v["PH"].notna().any():
    
    # 1. Crie o DataFrame temporário (com cópia)
    df_calculos_temp = df_v.dropna(subset=["PH"]).copy() 
    
    # 2. CALCULAR POH PRIMEIRO DENTRO DO DATAFRAME TEMPORÁRIO
    # POH = 14 - PH
    df_calculos_temp["POH"] = 14.0 - df_calculos_temp["PH"] # <-- COLUNA POH CRIADA AQUI
    
    # 3. Calcular Concentração de H+
    # [H+] = 10^-pH
    df_calculos_temp["Concentracao_H+"] = np.power(10.0, -df_calculos_temp["PH"])
    
    # 4. Calcular Concentração de OH- USANDO POH (agora ela existe no df_calculos_temp)
    # [OH-] = 10^-pOH
    df_calculos_temp["Concentracao_OH-"] = np.power(10.0, -df_calculos_temp["POH"])
    
    # 5. ATRIBUIR OS NOVOS VALORES DE VOLTA PARA df_v USANDO .loc
    
    # Colunas a serem transferidas de df_calculos_temp para df_v
    new_cols = ["Concentracao_H+", "POH", "Concentracao_OH-"]
    
    for col in new_cols:
         df_v.loc[df_calculos_temp.index, col] = df_calculos_temp[col]
         
else:
    # Garantir que as colunas existam, mesmo que vazias
    for col in ["Concentracao_H+", "POH", "Concentracao_OH-"]:
        df_v[col] = np.nan
# --------------------
# TABELA DE CÁLCULOS QUÍMICOS (COM NOTAÇÃO CIENTÍFICA)
# --------------------
st.markdown("---")
st.subheader("🔬 Cálculos Químicos Derivados do PH e Turbidez")
st.markdown(
    """
    Nesta tabela, foi expandida a análise química aplicando relações estequiométricas fundamentais aos valores de pH medidos. Foram calculados o pOH($14 - \t{pH}$), bem como as concentrações molares de íons ($[10^{-\t{pH}}]$) e ($[10^{-\t{pOH}}]$).
    """
)

# Selecionar apenas as colunas necessárias e remover linhas com PH nulo
# Certifique-se de que as colunas de POH e Concentrações já foram calculadas em df_v (como no bloco final do seu código).
df_calculos_final = df_v.dropna(subset=["PH", "POH", "Concentracao_H+", "Concentracao_OH-"]).copy()

if df_calculos_final.empty:
    st.info("Não há dados de pH disponíveis para realizar os cálculos ou colunas calculadas não foram encontradas.")
else:
    # 1. Selecionar e formatar as colunas para exibição
    cols_display = ["Descricao", "PH", "Turbidez", "Concentracao_H+", "POH", "Concentracao_OH-"]
    
    # 2. Garantir que apenas colunas existentes sejam selecionadas
    final_cols = [c for c in cols_display if c in df_calculos_final.columns]

    df_display = df_calculos_final[final_cols]
    
    # 3. Aplicar o estilo de notação científica
    # O formato '{:.2e}' significa: notação exponencial (e) com duas casas decimais (.2)
    format_mapping = {
        "Concentracao_H+": "{:.2e}",
        "Concentracao_OH-": "{:.2e}"
    }

    # O to_string() é uma alternativa que funciona bem em alguns casos, mas
    # o .style.format() do st.dataframe é o método mais recomendado pelo Streamlit.
    st.dataframe(df_display.style.format(format_mapping), use_container_width=True)

    # 4. Botão de download (usa o DataFrame original sem formatação para garantir a precisão total no CSV)
    csv_calc = df_calculos_final.to_csv(index=False).encode("utf-8")
    st.download_button("Baixar CSV (Cálculos Químicos)", csv_calc,
                        file_name="calculos_quimicos.csv", mime="text/csv")

# 1) Barra — Nº amostras por ponto
with col1:
    st.subheader("🚩Amostras por ponto")
    st.markdown(
    """
    O gráfico de barras quantifica a amostra por cada localidade coletada dentro do campus e arredores.
    """
)
    bar_df = df_v.groupby("Nome_Ponto").size().reset_index(name="n")
    fig = px.bar(bar_df, x="Nome_Ponto", y="n", text="n", title="Quantidade de amostras por ponto")
    fig.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig, use_container_width=True)

# 2) Dispersão — PH vs Turbidez
with col2:
   st.subheader("🧪 PH x Turbidez")
   st.markdown(
    """
    O gráfico de dispersão cruza as variáveis de pH, turbidez e qualidade seguindo os parâmetros pré-definidos.
    """
   )
   if df_v["PH"].notna().any() and df_v["Turbidez"].notna().any():
        fig2 = px.scatter(
            df_v, x="PH", y="Turbidez",
            color="Qualidade",
            hover_data=["Descricao", "Nome_Ponto"],
            title="Relação entre pH e Turbidez"
        )
        st.plotly_chart(fig2, use_container_width=True)
   else:
        st.info("Sem dados suficientes para scatter.")

# 3) Boxplot — Turbidez por ponto
with col3:
    st.subheader("⚗️ Distribuição da Turbidez por ponto")
    st.markdown(
    """
    O gráfico boxplot categoriza as amostras com base na turvação.
    """
   )
    if df_v["Turbidez"].notna().any():
        fig3 = px.box(df_v, x="Nome_Ponto", y="Turbidez", points="all",
                      title="Boxplot da Turbidez por ponto")
        fig3.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig3, use_container_width=True)
    else:
        st.info("Sem dados de turbidez.")

# 4) Pizza — distribuição por qualidade
with col4:
    st.subheader("💧 Distribuição por Qualidade")
    st.markdown(
    """
    O gráfico pizza apresenta a qualidade das amostras com base na turbidez e PH.
    """
   )
    pie_df = df_v["Qualidade"].value_counts().reset_index()
    pie_df.columns = ["Qualidade", "count"]
    fig4 = px.pie(pie_df, values="count", names="Qualidade", title="Proporção por qualidade")
    st.plotly_chart(fig4, use_container_width=True)
# --------------------
# GRÁFICOS (Histogramas)
# --------------------

st.markdown("---")
st.subheader("📈 Distribuição de Frequência das Variáveis Chave")

# Criar mais uma linha de colunas
col5, col6 = st.columns(2)

# 5) Histograma — Distribuição do PH
with col5:
    st.subheader("PH")
    st.markdown(
    """
    Este histograma mostra a frequência (Contagem) dos valores de pH. Ele permite identificar a distribuição e os valores mais comuns (moda) de pH nas amostras coletadas, indicando a tendência de acidez ou alcalinidade.
    """
    )
    if df_v["PH"].notna().any():
        # bins='auto' deixa o Plotly decidir o número ideal de barras
        fig5 = px.histogram(df_v, x="PH", nbins=20, title="Distribuição de Frequência do PH")
        fig5.update_traces(marker_color='#1f77b4') # Cor padrão do Plotly para consistência
        st.plotly_chart(fig5, use_container_width=True)
    else:
        st.info("Sem dados de pH suficientes para o histograma.")

# 6) Histograma — Distribuição da Turbidez
with col6:
    st.subheader("Turbidez")
    st.markdown(
    """
    Este histograma exibe a frequência (Contagem) dos valores de Turbidez. Ele ajuda a visualizar a concentração de amostras em diferentes faixas de turvação, sendo útil para avaliar a qualidade geral da água em termos de partículas suspensas.
    """
    )
    if df_v["Turbidez"].notna().any():
        fig6 = px.histogram(df_v, x="Turbidez", nbins=20, title="Distribuição de Frequência da Turbidez")
        fig6.update_traces(marker_color='#ff7f0e') # Outra cor padrão do Plotly
        st.plotly_chart(fig6, use_container_width=True)
    else:
        st.info("Sem dados de Turbidez suficientes para o histograma.")
# --------------------
# TABELA PRINCIPAL
# --------------------
st.markdown("---")
st.subheader("🎲 Tabela com dados tratados")
st.markdown(
 """
 Esta tabela consolida todas as variáveis monitoradas, confrontando medições instrumentais.
 """
)
st.dataframe(df_v, use_container_width=True)

# --------------------
# MAPA (se houver Latitude/Longitude)
# --------------------
st.markdown("---")
st.subheader("🗺️ Mapa de amostras (Latitude / Longitude)")

st.markdown(
 """
 O mapa interativo apresenta a plotagem geoespacial das amostras baseada nas coordenadas de latitude e longitude capturadas durante a coleta.
 """
)

if "Latitude" in df_v.columns and "Longitude" in df_v.columns and df_v["Latitude"].notna().any() and df_v["Longitude"].notna().any():
    df_map = df_v.dropna(subset=["Latitude", "Longitude"]).copy()
    # se muitos pontos, amostrar
    max_points = 2000
    if len(df_map) > max_points:
        df_map = df_map.sample(max_points, random_state=0)
        st.caption(f"Amostragem de {max_points} pontos para visualização (total original: {len(df_v)})")
    hover_cols = [c for c in ["Descricao", "Nome_Ponto", "Turbidez", "PH", "Volts"] if c in df_map.columns]
    fig_map = px.scatter_mapbox(df_map, lat="Latitude", lon="Longitude",
                               hover_name="Nome_Ponto" if "Nome_Ponto" in df_map.columns else None,
                               hover_data=hover_cols,
                               size="Turbidez" if "Turbidez" in df_map.columns else None,
                               zoom=11, height=600)
    fig_map.update_layout(mapbox_style="open-street-map", margin={"r":0,"t":0,"l":0,"b":0})
    st.plotly_chart(fig_map, use_container_width=True)
else:
    st.info("Não há coordenadas (Latitude/Longitude) disponíveis para plotar o mapa.")


# --------------------
# MATRIZ DE CORRELAÇÃO
# --------------------
st.markdown("---")
st.subheader("📒 Matriz de Correlação")
st.markdown(
 """
 A matriz exibe os coeficientes de correlação entre as variáveis numéricas do estudo efetuado.
 """
)
# Lista completa de colunas candidatas para correlação (incluindo as calculadas)
all_numeric_candidates = [
    "PH", "Turbidez", "Volts", "Umidade", "Temperatura", 
    "POH", "Concentracao_H+", "Concentracao_OH-", "Volts_Sensor"
]

# Selecionar colunas numéricas candidatas para correlação
# Usamos a lista estendida, verificando se a coluna existe em df_v
numeric_candidates = [c for c in all_numeric_candidates if c in df_v.columns]

if not numeric_candidates:
    # fallback: pegar quaisquer colunas numéricas
    numeric_candidates = df_v.select_dtypes(include=[np.number]).columns.tolist()

if numeric_candidates:
    st.markdown("Escolha as colunas para incluir na matriz de correlação:")
    # O default agora inclui as novas colunas
    default_selection = [c for c in numeric_candidates if c in all_numeric_candidates]
    selected_corr = st.multiselect("Colunas numéricas", numeric_candidates, default=default_selection)

    if len(selected_corr) >= 2:
        corr_df = df_v[selected_corr].copy()
        corr_df = corr_df[(corr_df["Volts_Sensor"] > 0) & (corr_df["Volts_Sensor"] <= 9)]
        # remover linhas com todos NaN nas colunas selecionadas
        corr_df = corr_df.dropna(how="all", subset=selected_corr)
        if corr_df.empty or corr_df.dropna().shape[0] < 2:
            st.info("Não há dados suficientes não-nulos para calcular correlação.")
        else:
            # Cálculo da correlação
            corr = corr_df.corr(method="pearson")
            
            # Plotar heatmap interativo
            fig_corr = px.imshow(corr,
                                 text_auto=True,
                                 aspect="auto",
                                 color_continuous_scale="RdBu_r",
                                 zmin=-1, zmax=1,
                                 labels=dict(x="Variáveis", y="Variáveis", color="Correlação"))
            fig_corr.update_layout(height=500)
            st.plotly_chart(fig_corr, use_container_width=True)

            # opcional: tabela da correlação
            with st.expander("Ver tabela de correlação (valores)"):
                st.dataframe(corr.round(3), use_container_width=True)
    else:
        st.info("Selecione ao menos duas colunas numéricas para calcular correlação.")
else:
    st.info("Não foram detectadas colunas numéricas para correlação.")
    import streamlit as st
import glob
import os # Já deve estar importado se você usa os.path ou glob

# --------------------
# GALERIA DE IMAGENS (NOVO BLOCO)
# --------------------

st.markdown("---")
st.subheader("Galeria de Fotos")

# 1. Define o caminho da pasta
PASTA_FOTOS = "fotos"

# 2. Verifica se a pasta existe
if not os.path.isdir(PASTA_FOTOS):
    st.error(f"A pasta de fotos '{PASTA_FOTOS}' não foi encontrada. Verifique o caminho.")
else:
    # 3. Lista todos os arquivos de imagem na pasta (jpg, jpeg, png)
    # glob.glob é usado para encontrar todos os arquivos que correspondem ao padrão
    image_paths = []
    
    # Adiciona JPGs
    image_paths.extend(glob.glob(os.path.join(PASTA_FOTOS, "*.jpg")))
    image_paths.extend(glob.glob(os.path.join(PASTA_FOTOS, "*.jpeg")))
    
    # Adiciona PNGs
    image_paths.extend(glob.glob(os.path.join(PASTA_FOTOS, "*.png")))

    if not image_paths:
        st.info(f"Nenhuma foto (JPG, JPEG ou PNG) encontrada na pasta '{PASTA_FOTOS}'.")
    else:
        # 4. Cria colunas para exibir as imagens (ex: 3 colunas)
        num_cols = 3
        cols = st.columns(num_cols)
        
        st.markdown(f"Exibindo {len(image_paths)} fotos encontradas:")

        # 5. Itera sobre os caminhos e exibe as imagens
        for i, img_path in enumerate(image_paths):
            col_index = i % num_cols # Determina em qual coluna a imagem será exibida
            
            with cols[col_index]:
                # Exibe a imagem, definindo o caminho como legenda
                st.image(img_path, use_container_width=True)