import pandas as pd

# Mapeamento das palavras-chave para cada curso
CURSOS = {
    "Desenvolvimento de Sistemas": [
        "informática", "tecnologia", "programação", "desenvolvedor", "computadores", "sistemas", "soluções tecnológicas", "startups", "programação e desenvolvimento de sistemas"
    ],
    "Ciência de Dados": [
        "estatística", "dados", "analista de dados", "aplicar técnicas estatísticas", "algoritmos", "otimizar", "coletar dados", "ciência de dados"
    ],
    "Enfermagem": [
        "biologia", "enfermagem", "saúde", "enfermeiro", "cuidado com a saúde", "bem-estar", "hospitais", "clínicas", "pessoas e cuidado com a saúde"
    ],
    "Matemática": [
        "matemática", "cálculos", "desafios lógicos", "números", "engenheiro", "cientista", "física", "química"
    ],
    "Humanas": [
        "história", "geografia", "filosofia", "debater ideias", "reflexões sociais", "professor", "pesquisador", "escritor", "humanas", "contextos sociais", "sala de aula", "comunidades"
    ]
}

def pontua_resposta(resposta):
    resposta = str(resposta).lower()
    for curso, palavras in CURSOS.items():
        for palavra in palavras:
            if palavra in resposta:
                return curso
    return None

def classifica_e_separa_cursos(csv_path):
    df = pd.read_csv(csv_path)
    alunos = []
    for idx, row in df.iterrows():
        pontuacao = {curso: 0 for curso in CURSOS.keys()}
        nome = row.get("Nome:", f"Aluno {idx+1}")
        for col in df.columns:
            curso = pontua_resposta(row[col])
            if curso:
                pontuacao[curso] += 1
        curso_final = max(pontuacao, key=pontuacao.get)
        alunos.append({
            "Nome": nome,
            "Curso_Indicado": curso_final,
            "Pontuacao": pontuacao[curso_final]
        })
    resultado_df = pd.DataFrame(alunos)
    resultado_df.to_csv('classificacao_cursos.csv', index=False)

    # Separar os grupos por curso
    for curso in CURSOS.keys():
        grupo = resultado_df[resultado_df['Curso_Indicado'] == curso]
        nome_arquivo = f'alunos_{curso.replace(" ", "_")}.csv'
        grupo.to_csv(nome_arquivo, index=False)
        print(f'Grupo do curso "{curso}" salvo em: {nome_arquivo}')
        print(grupo[["Nome", "Curso_Indicado"]])

if __name__ == "__main__":
    classifica_e_separa_cursos('tcc.csv')