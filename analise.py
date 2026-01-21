import pandas as pd

# Ler os dados
dados = pd.read_csv("dados_alunos.csv")

# Cálculo das médias
media_matematica = dados["matematica"].mean()
media_portugues = dados["portugues"].mean()

# Correlação entre faltas e notas
correlacao_matematica = dados["faltas"].corr(dados["matematica"])
correlacao_portugues = dados["faltas"].corr(dados["portugues"])

# Identificar alunos em risco
alunos_risco = dados[(dados["matematica"] < 6) | (dados["portugues"] < 6)]

# Criar relatório
with open("resultados.txt", "w", encoding="utf-8") as f:
    f.write("RELATÓRIO DE DESEMPENHO ESCOLAR\n\n")
    f.write(f"Média em Matemática: {media_matematica:.2f}\n")
    f.write(f"Média em Português: {media_portugues:.2f}\n\n")
    f.write(f"Correlação Faltas x Matemática: {correlacao_matematica:.2f}\n")
    f.write(f"Correlação Faltas x Português: {correlacao_portugues:.2f}\n\n")
    f.write("Alunos em risco de reprovação:\n")
    f.write(alunos_risco.to_string(index=False))

print("Análise concluída. Relatório salvo em 'resultados.txt'.")
