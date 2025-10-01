import pandas as pd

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

def classifica_e_separa_porcentagem(csv_path):
    df = pd.read_csv(csv_path)
    alunos = []

    for idx, row in df.iterrows():
        pontuacao = {curso: 0 for curso in CURSOS}
        nome = row.get("Nome:", f"Aluno {idx+1}")
        respostas_totais = 0

        for col in df.columns:
            curso = pontua_resposta(row[col])
            if curso:
                pontuacao[curso] += 1
                respostas_totais += 1

        porcentagens = {}
        for curso, pontos in pontuacao.items():
            porcentagem = round(100 * pontos / respostas_totais, 2) if respostas_totais > 0 else 0.0
            porcentagens[curso] = porcentagem

        curso_final = max(porcentagens, key=porcentagens.get)
        aluno_info = {
            "Nome": nome,
            "Curso_Indicado": curso_final,
            **{f"Porcentagem_{curso.replace(' ', '_')}": porcentagens[curso] for curso in CURSOS}
        }
        alunos.append(aluno_info)

    resultado_df = pd.DataFrame(alunos)
    resultado_df.to_csv('classificacao_cursos_porcentagem.csv', index=False)

    # Separar e salvar arquivos por curso
    for curso in CURSOS:
        grupo = resultado_df[resultado_df['Curso_Indicado'] == curso]
        nome_arquivo = f'alunos_{curso.replace(" ", "_")}.csv'
        grupo.to_csv(nome_arquivo, index=False)
        print(f'Arquivo gerado: {nome_arquivo} com {len(grupo)} alunos.')

if __name__ == "__main__":
    classifica_e_separa_porcentagem('tcc.csv')