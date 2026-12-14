"""Benchmark de desempenho da Biblioteca Digital."""

import math
import platform
import statistics
import sys

from datetime import datetime
from pathlib import Path
from time import perf_counter_ns

from biblioteca import Biblioteca


VOLUMES = (100, 500, 1000)
REPETICOES = 30
LIMITE_MS = 1000.0

PROJETO = Path(__file__).resolve().parent


def preparar_biblioteca(volume):
    """Cria uma biblioteca isolada com dados sintéticos."""

    biblioteca = Biblioteca()

    for numero in range(1, volume + 1):
        biblioteca.adicionar_livro(
            f"Livro de Teste {numero:04d}",
            f"Autor {numero:04d}",
            "Tecnologia"
        )

    biblioteca.registrar_usuario("Usuario Benchmark")

    return biblioteca


def preparar_operacao(volume, identificador):
    """Prepara o cenário fora do intervalo cronometrado."""

    b = preparar_biblioteca(volume)

    if identificador == "TP01":
        return lambda: b.adicionar_livro(
            "Livro adicional", "Autor", "Programação"
        )

    if identificador == "TP02":
        return lambda: b.buscar_livro(volume)

    if identificador == "TP03":
        return lambda: b.pesquisar_livros("Tecnologia")

    if identificador == "TP04":
        return b.listar_livros

    if identificador == "TP05":
        b.registrar_emprestimo(1, 1)
        return b.listar_disponiveis

    if identificador == "TP06":
        return lambda: b.registrar_usuario(
            "Novo Usuario Benchmark"
        )

    if identificador == "TP07":
        return lambda: b.registrar_emprestimo(volume, 1)

    if identificador == "TP08":
        emprestimo = b.registrar_emprestimo(volume, 1)
        return lambda: b.registrar_devolucao(
            emprestimo["id"]
        )

    if identificador == "TP09":
        return lambda: b.remover_livro(volume)

    if identificador == "TP10":
        b.registrar_emprestimo(volume, 1)
        return b.listar_emprestados

    raise ValueError("Operação desconhecida.")


def medir(operacao):
    """Mede exclusivamente a execução da operação."""

    inicio = perf_counter_ns()

    operacao()

    fim = perf_counter_ns()

    return (fim - inicio) / 1_000_000


def percentil_95(amostras):
    """Calcula o P95 pelo método nearest rank."""

    ordenadas = sorted(amostras)

    indice = math.ceil(0.95 * len(ordenadas)) - 1

    return ordenadas[indice]


OPERACOES = [
    ("TP01", "Adicionar livro"),
    ("TP02", "Buscar livro por ID"),
    ("TP03", "Pesquisar livros"),
    ("TP04", "Listar acervo"),
    ("TP05", "Listar disponíveis"),
    ("TP06", "Registrar usuário"),
    ("TP07", "Registrar empréstimo"),
    ("TP08", "Registrar devolução"),
    ("TP09", "Remover livro"),
    ("TP10", "Listar emprestados"),
]


def executar_benchmark():

    resultados = []

    for volume in VOLUMES:

        print()
        print("=" * 75)
        print(f"VOLUME DO ACERVO: {volume} LIVROS")
        print("=" * 75)

        for identificador, descricao in OPERACOES:

            # Aquecimento fora das amostras oficiais.
            aquecimento = preparar_operacao(
                volume, identificador
            )

            aquecimento()

            amostras = []

            for _ in range(REPETICOES):

                operacao = preparar_operacao(
                    volume, identificador
                )

                amostras.append(medir(operacao))

            resultado = {
                "id": identificador,
                "operacao": descricao,
                "volume": volume,
                "minimo": min(amostras),
                "media": statistics.mean(amostras),
                "mediana": statistics.median(amostras),
                "p95": percentil_95(amostras),
                "maximo": max(amostras),
            }

            resultado["status"] = (
                "DRS"
                if resultado["maximo"] < LIMITE_MS
                else "NDRS"
            )

            resultados.append(resultado)

            print(
                f"{identificador} | "
                f"{descricao:24} | "
                f"Media: {resultado['media']:9.4f} ms | "
                f"P95: {resultado['p95']:9.4f} ms | "
                f"Max: {resultado['maximo']:9.4f} ms | "
                f"{resultado['status']}"
            )

    return resultados


def gerar_relatorio(resultados):

    aprovados = sum(
        item["status"] == "DRS"
        for item in resultados
    )

    total_medicoes = len(resultados) * REPETICOES

    pior = max(
        resultados,
        key=lambda item: item["maximo"]
    )

    linhas = [
        "# Relatório de Desempenho",
        "",
        "## SENAC - Projeto Final Integrador",
        "",
        "**Sistema:** Biblioteca Digital",
        "",
        "**Requisito:** RNF10",
        "",
        f"**Data:** {datetime.now().isoformat(timespec='seconds')}",
        "",
        "## 1. Ambiente",
        "",
        f"- Sistema operacional: {platform.system()} {platform.release()}",
        f"- Arquitetura: {platform.machine()}",
        f"- Python: {platform.python_version()}",
        "- Armazenamento: memória RAM.",
        "- Dados: sintéticos.",
        "",
        "## 2. Metodologia",
        "",
        "- Volumes: 100, 500 e 1.000 livros.",
        "- Dez operações avaliadas por volume.",
        "- Trinta repetições por operação e volume.",
        "- Uma execução de aquecimento por cenário.",
        "- Cronometragem com `time.perf_counter_ns()`.",
        "- Preparação dos dados fora do intervalo medido.",
        "- P95 calculado pelo método nearest rank.",
        "- Limite: tempo máximo observado inferior a 1.000 ms.",
        "",
        "## 3. Resultados",
        "",
        "Todos os tempos estão expressos em milissegundos.",
        "",
        "| ID | Operação | Livros | Mínimo | Média | Mediana | P95 | Máximo | Status |",
        "|---|---|---:|---:|---:|---:|---:|---:|---|"
    ]

    for item in resultados:

        linhas.append(
            f"| {item['id']} | "
            f"{item['operacao']} | "
            f"{item['volume']} | "
            f"{item['minimo']:.4f} | "
            f"{item['media']:.4f} | "
            f"{item['mediana']:.4f} | "
            f"{item['p95']:.4f} | "
            f"{item['maximo']:.4f} | "
            f"{item['status']} |"
        )

    linhas.extend([
        "",
        "## 4. Resultado consolidado",
        "",
        f"- Cenários aprovados: {aprovados}/{len(resultados)}.",
        f"- Total de medições: {total_medicoes}.",
        f"- Maior tempo observado: {pior['maximo']:.4f} ms.",
        f"- Operação correspondente: {pior['operacao']}.",
        f"- Volume correspondente: {pior['volume']} livros.",
        f"- RNF10 (operações internas): {'DRS' if aprovados == len(resultados) else 'NDRS'}.",
        "",
        "## 5. Limitações",
        "",
        "- Resultados específicos do ambiente avaliado.",
        "- Não representa teste de carga concorrente.",
        "- Não avalia persistência em banco de dados.",
        "- Não inclui renderização da interface ou espera por entrada humana.",
        "- Não garante o mesmo desempenho em outros equipamentos.",
        ""
    ])

    destino = PROJETO / "relatorio_desempenho.md"

    destino.write_text(
        "\n".join(linhas),
        encoding="utf-8"
    )

    print()
    print("=" * 48)
    print("RELATORIO CONSOLIDADO DE DESEMPENHO")
    print("=" * 48)
    print(f"Cenarios avaliados:   {len(resultados)}")
    print(f"Cenarios aprovados:   {aprovados}")
    print(f"Cenarios reprovados:  {len(resultados) - aprovados}")
    print(f"Total de medicoes:    {total_medicoes}")
    print(f"Maior tempo:          {pior['maximo']:.4f} ms")
    print(f"Operacao mais lenta:  {pior['operacao']}")
    print(f"Volume correspondente: {pior['volume']} livros")
    print(f"Limite permitido:     {LIMITE_MS:.0f} ms")
    print(f"RNF10 - Operacoes internas: {'DRS' if aprovados == len(resultados) else 'NDRS'}")

    return aprovados == len(resultados)


if __name__ == "__main__":

    resultados = executar_benchmark()

    aprovado = gerar_relatorio(resultados)

    sys.exit(0 if aprovado else 1)