#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Agente ROTINA: monta um plano de uma página com 4 respostas.

Carlos Veiga · @ocarlosveiga · Prompt responde. Agente trabalha.
"""
import argparse
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).resolve().parents[1]
DISCLAIMER = "Conteúdo educacional. Não é recomendação individual de investimento."


def perguntar(rotulo, atual):
    if atual:
        return atual.strip()
    return input(rotulo + " ").strip() or "não informado"


def plano(tempo, sessao, pares, nivel):
    agora = datetime.now(ZoneInfo("America/Sao_Paulo")).strftime("%d/%m/%Y %H:%M")
    return f"""MINHA ROTINA DE FOREX · /minha-rotina
Gerado em {agora} (horário de Brasília)

SUAS RESPOSTAS
• Tempo por dia: {tempo}
• Sessão: {sessao}
• Pares: {pares}
• Nível: {nivel}

ANTES
• Separe o tempo que você informou ({tempo}) e leia a agenda do dia em horário de Brasília.
• Anote os eventos de alto impacto que caem na sessão {sessao}.
• Escolha de antemão o que vai observar em: {pares}.

DURANTE
• Acompanhe a sessão {sessao} e os pares que você listou.
• Se sair uma notícia importante, anote o horário e o que mudou.
• Nível informado: {nivel}. Se for iniciante, fique na leitura e no registro.

DEPOIS
• Escreva em 3 linhas o que você observou.
• Marque se seguiu o próprio plano: sim ou não.
• Guarde a anotação para comparar na próxima semana.

Este plano organiza estudo e rotina. Ele não envia ordens e não diz o que operar.

Prompt responde. Agente trabalha.
{DISCLAIMER}
"""


def main():
    ap = argparse.ArgumentParser(description="Monta a rotina de Forex com 4 respostas")
    ap.add_argument("--tempo")
    ap.add_argument("--sessao")
    ap.add_argument("--pares")
    ap.add_argument("--nivel")
    ap.add_argument("--exemplo", action="store_true", help="usa respostas fictícias de exemplo")
    a = ap.parse_args()
    if a.exemplo:
        tempo, sessao, pares, nivel = "45 minutos", "Londres", "EURUSD, GBPUSD", "iniciante"
        marca = "EXEMPLO FICTÍCIO\n"
    else:
        tempo = perguntar("1/4 Quanto tempo por dia você tem?", a.tempo)
        sessao = perguntar("2/4 Qual sessão você acompanha?", a.sessao)
        pares = perguntar("3/4 Quais pares você olha?", a.pares)
        nivel = perguntar("4/4 Qual é o seu nível?", a.nivel)
        marca = ""
    texto = marca + plano(tempo, sessao, pares, nivel)
    destino = RAIZ / "saidas" / "minha-rotina.md"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text(texto, encoding="utf-8")
    print(texto, end="")
    print(f"Salvo em: {destino}")


if __name__ == "__main__":
    main()
