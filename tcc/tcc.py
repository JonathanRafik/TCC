import pandas as pd

def separa_grupos_por_curso(classificacao_path):
    df = pd.read_csv(classificacao_path)
    cursos = df['Curso_Indicado'].unique()
    for curso in cursos:
        grupo = df[df['Curso_Indicado'] == curso]
        # Salva um arquivo para cada grupo
        nome_arquivo = f'alunos_{curso.replace("/", "_").replace(" ", "_")}.csv'
        grupo.to_csv(nome_arquivo, index=False)
        print(f'Grupo do curso "{curso}" salvo em: {nome_arquivo}')
        print(f'Alunos desse grupo:')
        print(grupo[['Nome', 'Curso_Indicado']])

if __name__ == "__main__":
    separa_grupos_por_curso('classificacao_cursos.csv')