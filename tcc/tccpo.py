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

def classifica_cursos_com_porcentagem(csv_path, resultado_path='classificacao_cursos_porcentagem.csv'):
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

        # Calcula porcentagem para cada curso
        porcentagens = {}
        for curso, pontos in pontuacao.items():
            if respostas_totais > 0:
                porcentagem = round(100 * pontos / respostas_totais, 2)
            else:
                porcentagem = 0.0
            porcentagens[curso] = porcentagem

        curso_final = max(porcentagens, key=porcentagens.get)
        alunos.append({
            "Nome": nome,
            "Curso_Indicado": curso_final,
            "Porcentagem_Desenvolvimento_de_Sistemas": porcentagens["Desenvolvimento de Sistemas"],
            "Porcentagem_Ciencia_de_Dados": porcentagens["Ciência de Dados"],
            "Porcentagem_Enfermagem": porcentagens["Enfermagem"],
            "Porcentagem_Matematica": porcentagens["Matemática"],
            "Porcentagem_Humanas": porcentagens["Humanas"],
        })

    resultado_df = pd.DataFrame(alunos)
    resultado_df.to_csv(resultado_path, index=False)
    print(f'Resultados salvos em {resultado_path}')
    for aluno in alunos:
        print(f"{aluno['Nome']}: {aluno['Curso_Indicado']} (Desenvolvimento de Sistemas: {aluno['Porcentagem_Desenvolvimento_de_Sistemas']}%, "
              f"Ciência de Dados: {aluno['Porcentagem_Ciencia_de_Dados']}%, Enfermagem: {aluno['Porcentagem_Enfermagem']}%, "
              f"Matemática: {aluno['Porcentagem_Matematica']}%, Humanas: {aluno['Porcentagem_Humanas']}%)")

if __name__ == "__main__":
    classifica_cursos_com_porcentagem('tcc.csv')