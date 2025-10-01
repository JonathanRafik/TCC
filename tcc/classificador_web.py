import streamlit as st
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
import io
import numpy as np

# --- 0. CONFIGURAÇÃO E DADOS ---

# Configuração da página do Streamlit
st.set_page_config(
    page_title="Classificador Vocacional ML",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Dados CSVs (Mantidos do Código Anterior)
csv_ciencia_dados = """Nome,Curso_Indicado,Pontuacao
Agata vitoria,Ciência de Dados,4
Kaique Rodrigues Dos Anjos,Ciência de Dados,11
Samyra Beatriz da Silva santos,Ciência de Dados,4
Murilo Brito Souza,Ciência de Dados,5
Arthur Dias Cardoso,Ciência de Dados,5
Arthur Batista Coelho,Ciência de Dados,7
Kamylla gomes,Ciência de Dados,8
Isadora Viana,Ciência de Dados,3
Layene Mayra Ferreira da Silva ,Ciência de Dados,5
Lohanny Mendes Viana ,Ciência de Dados,7
Cauã ,Ciência de Dados,5
João Pedro Félix dos santos ,Ciência de Dados,4
Luciele vitória Martins de Abreu ,Ciência de Dados,3
Maria Clara Souza de Moura,Ciência de Dados,9
Jorge Luiz Costa Santos ,Ciência de Dados,4
Ruan Vinícius Santos da Silva ,Ciência de Dados,6
Kemilly Fernanda da cruz ,Ciência de Dados,5
MARIA CLARA BISPO SANTOS,Ciência de Dados,7
Isabella Genuíno Deters,Ciência de Dados,6
Raphaela Rodrigues Mendes,Ciência de Dados,7
Samuel Heitor Ferreira da silva,Ciência de Dados,5
Ana Júlia Soares de Pieri ,Ciência de Dados,7
Pedro Henrick dimas,Ciência de Dados,8
Gabriel Dias Barbosa ,Ciência de Dados,5
Adriano Henrique Lima Carrara,Ciência de Dados,3
Wellington Souza do Nascimento,Ciência de Dados,7
"""
csv_desenvolvimento_sistemas = """Nome,Curso_Indicado,Pontuacao
YASMIN VITÓRIA DE JESUS SALES,Desenvolvimento de Sistemas,7
,Desenvolvimento de Sistemas,9
Ketellyn,Desenvolvimento de Sistemas,6
Vitória da Silva pereira,Desenvolvimento de Sistemas,4
Danilo de jesus lemos,Desenvolvimento de Sistemas,5
Davi josé godinho,Desenvolvimento de Sistemas,8
Gabrielle Viana costa ,Desenvolvimento de Sistemas,5
Leandro Batista dos Santos Dutra ,Desenvolvimento de Sistemas,8
Davy Dos Santos Da Silva,Desenvolvimento de Sistemas,8
Vinícius Gonçalves dos Santos ,Desenvolvimento de Sistemas,9
Fabrício Moraes ,Desenvolvimento de Sistemas,6
Bruno Antônio Ribeiro rocha,Desenvolvimento de Sistemas,6
Gabriel da Silva santos,Desenvolvimento de Sistemas,7
Kauã Matheus dos santos Freitas ,Desenvolvimento de Sistemas,5
Kevyn Abner de lima assunção ,Desenvolvimento de Sistemas,7
Henrry Lima de jesus,Desenvolvimento de Sistemas,5
Renan Cristianini de oliveira,Desenvolvimento de Sistemas,6
Pedro Henrique Martins Souza ,Desenvolvimento de Sistemas,7
Marcelo de Souza Pereira ,Desenvolvimento de Sistemas,8
Kauã Santana almeida,Desenvolvimento de Sistemas,3
Gabriela ,Desenvolvimento de Sistemas,3
Micaelen Novais Dos Santos,Desenvolvimento de Sistemas,4
João Henrique ,Desenvolvimento de Sistemas,4
Patrick Henrique da Silva ,Desenvolvimento de Sistemas,6
Guilherme bezerra da silva,Desenvolvimento de Sistemas,6
Pedro Henrique Neves Lourenço ,Desenvolvimento de Sistemas,7
Victor de oliveira Silva ,Desenvolvimento de Sistemas,3
fabio jesus dos santos ,Desenvolvimento de Sistemas,7
João vitor pegado da silva,Desenvolvimento de Sistemas,7
Guilherme Oliveira da Silva,Desenvolvimento de Sistemas,5
Vitor Gabriel Santiago Santos ,Desenvolvimento de Sistemas,7
Antônio pontes ,Desenvolvimento de Sistemas,9
Anderson Elias Pinheiro do Carmo,Desenvolvimento de Sistemas,8
Rogéria Cícera de Silva ,Desenvolvimento de Sistemas,8
Samuel Nascimento de Oliveira,Desenvolvimento de Sistemas,8
emilly ,Desenvolvimento de Sistemas,8
PABLO,Desenvolvimento de Sistemas,8
Ellton,Desenvolvimento de Sistemas,5
Guilherme matos,Desenvolvimento de Sistemas,7
PABLO,Desenvolvimento de Sistemas,7
Claudio Henrique Lima Bispo,Desenvolvimento de Sistemas,5
Maria Rita ,Desenvolvimento de Sistemas,6
Giovana Rodrigues dos Santos ,Desenvolvimento de Sistemas,7
Kevyn Ryan Alves Santos ,Desenvolvimento de Sistemas,5
Lavinya nawany Miranda da Silva ,Desenvolvimento de Sistemas,6
Flávia Ferreira Mendes,Desenvolvimento de Sistemas,5
Marjorie Monção Paulista,Desenvolvimento de Sistemas,6
Isabella Maria Pereira Silva,Desenvolvimento de Sistemas,7
Gabriel Rosa,Desenvolvimento de Sistemas,6
Yasmin Lopes dos Santo,Desenvolvimento de Sistemas,3
Yara de morais Alcântara da Silva ,Desenvolvimento de Sistemas,8
Nicoli Almeida de Oliveira ,Desenvolvimento de Sistemas,8
,Desenvolvimento de Sistemas,3
Nataly Pereira Calisto,Desenvolvimento de Sistemas,3
"""
csv_enfermagem = """Nome,Curso_Indicado,Pontuacao
Anne Gabrielle Ferreira Oliveira ,Enfermagem,6
Fernanda karoyne de Jesus oliveira ,Enfermagem,6
Ana Beatriz Aquino dos Santos ,Enfermagem,8
Isabelly galindo,Enfermagem,5
Samilly da Silva Marques ,Enfermagem,5
Ester Cunha Dos Santos,Enfermagem,3
Juliana Silva De Santana ,Enfermagem,7
Karoline Silva Bueno ,Enfermagem,7
Laiz Brito Oliveira Alencar ,Enfermagem,8
Luiz Henrique ,Enfermagem,6
Salomão pereira de souza,Enfermagem,5
Richard ,Enfermagem,5
Ana Carolina da Silva Santos ,Enfermagem,5
Matias Fernandes da rocha ,Enfermagem,5
Julia estefane batista da silva,Enfermagem,6
Adrianny Garcia Moreira,Enfermagem,8
Adryelle Julia de melo santana,Enfermagem,7
Rafaella,Enfermagem,5
Julio cesar,Enfermagem,6
Isabella coza,Enfermagem,7
geovanna Souza de Jesus Santos ,Enfermagem,4
Ricardo Bispo Dos Santos,Enfermagem,7
Ana Clara Isabel dá silva,Enfermagem,4
Daniel Oliveira Alcantara ,Enfermagem,4
Karoline Barbosa da Siva,Enfermagem,7
Antony Calisto Barbosa.,Enfermagem,6
Washington Rafa da Silva ,Enfermagem,5
Millena de Paula Fontes,Enfermagem,5
"""
csv_humanas = """Nome,Curso_Indicado,Pontuacao
Lorena Santana Silva ,Humanas,8
Paulo Roberto Pereira Da Silva,Humanas,7
Aghata cristiani dos santos Brandão ,Humanas,5
Nicolly Bonfim Souza ,Humanas,4
Ana Clara Souza Dutra,Humanas,10
Gabrielly PEREIRA CAUSAS DE PAULA ,Humanas,5
Raquel Alves Jesus Da Silva ,Humanas,7
Anna Karollina Viana Ferreira ,Humanas,8
Ruan ,Humanas,6
Sophia Maia de Assis,Humanas,9
Juan Pablo da Silva Sousa ,Humanas,5
Maria Eduarda Alves Santos ,Humanas,11
Davy Costa Lopes de Lima ,Humanas,3
"""
csv_matematica = """Nome,Curso_Indicado,Pontuacao
Lívia Brito,Matemática,4
"""

# PERGUNTAS
PERGUNTAS = [
    ("Você gosta de resolver quebra-cabeças lógicos ou problemas complexos?", 2, "Dados/Matemática"),
    ("Você se sente confortável trabalhando com números e estatísticas?", 2, "Dados/Matemática"),
    ("Prefere analisar dados detalhados a tomar decisões rápidas?", 2, "Dados/Matemática"),
    ("Você tem paciência para buscar padrões em grandes volumes de informação?", 2, "Dados/Matemática"),
    ("Acha interessante usar a matemática para prever resultados?", 2, "Dados/Matemática"),
    ("Você tem interesse em como sites ou aplicativos são construídos?", 2, "Sistemas"),
    ("Você gosta de criar algo que tenha uma funcionalidade prática?", 2, "Sistemas"),
    ("Acha estimulante aprender novas linguagens de programação ou ferramentas digitais?", 2, "Sistemas"),
    ("Você lida bem com a solução de 'bugs' ou erros de código?", 2, "Sistemas"),
    ("Prefere a lógica de máquina (código) à subjetividade humana?", 2, "Sistemas"),
    ("Você se importa profundamente com o bem-estar físico e emocional de outras pessoas?", 2, "Enfermagem"),
    ("Você consegue manter a calma e a precisão em situações de alta pressão ou emergência?", 2, "Enfermagem"),
    ("Acha gratificante trabalhar diretamente no auxílio e recuperação de pacientes?", 2, "Enfermagem"),
    ("Você possui grande capacidade de escuta e empatia?", 2, "Enfermagem"),
    ("Considera a saúde e o corpo humano um campo de estudo fascinante?", 2, "Enfermagem"),
    ("Você se interessa por história, filosofia e o comportamento das sociedades?", 2, "Humanas"),
    ("Gosta de debater ideias, ler textos complexos e expressar opiniões de forma clara?", 2, "Humanas"),
    ("Você tem facilidade em entender diferentes culturas e pontos de vista?", 2, "Humanas"),
    ("Prefere carreiras que envolvam comunicação, ensino ou análise social?", 2, "Humanas"),
    ("Você busca entender as causas e os impactos dos fenômenos sociais?", 2, "Humanas"),
]

# --- 1. TREINAMENTO DO MODELO (Função com cache) ---

@st.cache_resource
def treinar_modelo():
    """Carrega dados, codifica e treina o modelo de classificação.
    A função é executada apenas uma vez graças ao st.cache_resource.
    """
    df = pd.concat([
        pd.read_csv(io.StringIO(csv_ciencia_dados)),
        pd.read_csv(io.StringIO(csv_desenvolvimento_sistemas)),
        pd.read_csv(io.StringIO(csv_enfermagem)),
        pd.read_csv(io.StringIO(csv_humanas)),
        pd.read_csv(io.StringIO(csv_matematica))
    ], ignore_index=True)
    df = df.drop('Nome', axis=1)
    
    # Codificação do RÓTULO (Curso_Indicado)
    encoder_output = LabelEncoder()
    df['curso_codificado'] = encoder_output.fit_transform(df['Curso_Indicado'])

    X = df[['Pontuacao']]
    y = df['curso_codificado']

    modelo = DecisionTreeClassifier()
    modelo.fit(X, y)
    
    return modelo, encoder_output

# --- 2. FUNÇÃO DE CLASSIFICAÇÃO ---

def classificar_perfil(pontuacao_total, modelo, encoder):
    """Recebe a pontuação e retorna o curso previsto."""
    dados_para_prever = np.array([[pontuacao_total]])
    previsao_codificada = modelo.predict(dados_para_prever)
    curso_previsto = encoder.inverse_transform(previsao_codificada)
    return curso_previsto[0].upper()


# --- 3. INTERFACE WEB (STREAMLIT) ---

# Carrega o modelo apenas uma vez
modelo_treinado, encoder = treinar_modelo()


st.title("🎯 Classificador Vocacional com Machine Learning")
st.markdown("---")
st.subheader("Avalie seu perfil respondendo às perguntas de 0 a 2:")
st.markdown("0 = **Discordo** | 1 = **Neutro** | 2 = **Concordo**")

# Inicializa a soma da pontuação
pontuacao_total = 0

# Cria um formulário para agrupar as perguntas e processar de uma vez
with st.form(key='formulario_avaliacao'):
    
    # Renderiza as perguntas com sliders
    for i, (pergunta, _, categoria) in enumerate(PERGUNTAS):
        # Usamos st.slider, que é excelente para esta escala (0 a 2)
        resposta = st.slider(
            label=f"**{i+1}. {pergunta}** (Categoria: {categoria})",
            min_value=0,
            max_value=2,
            value=1, # Valor inicial neutro
            key=f"q_{i}" # Chave única para o widget
        )
        pontuacao_total += resposta

    st.markdown("---")
    # Botão de submissão do formulário
    btn_finalizar = st.form_submit_button(label='Finalizar Avaliação e Ver Resultado', use_container_width=True)

# Lógica de processamento após o clique no botão
if btn_finalizar:
    
    # Classifica o perfil
    resultado = classificar_perfil(pontuacao_total, modelo_treinado, encoder)
    
    st.markdown("## ✅ Resultado da Classificação")
    st.markdown("---")
    
    # Exibe a pontuação total
    st.info(f"Sua pontuação total na avaliação foi: **{pontuacao_total}**")
    
    # Exibe o curso previsto com estilo
    st.balloons() # Efeitos visuais para o resultado!
    st.success(f"""
        Com base em suas respostas, a área que mais se alinha ao seu perfil é:
        # **{resultado}**
    """)