#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ==========================================================
# QUIZ FILOSÓFICO
# ----------------------------------------------------------
# Criei esse projeto para unir duas coisas que eu gosto:
# Filosofia e Programação.
# Aqui o jogador responde perguntas sobre grandes pensadores.
# Cada acerto vale 1 ponto.
# ==========================================================

import time
import random

# ----------------------------------------------------------
# Perguntas e Respostas
# ----------------------------------------------------------
# Montei uma lista de dicionários, porque assim posso
# adicionar novas perguntas facilmente.

perguntas = [
    {
        "pergunta": "Quem escreveu 'A República'?",
        "opcoes": ["Aristóteles", "Platão", "Socrates", "Descartes"],
        "resposta": "Platão"
    },
    {
        "pergunta": "Qual filósofo afirmou 'Penso, logo existo'?",
        "opcoes": ["Nietzsche", "Kant", "Descartes", "Marx"],
        "resposta": "Descartes"
    },
    {
        "pergunta": "Segundo Aristóteles, o ser humano é um animal...",
        "opcoes": ["político", "sagrado", "trabalhador", "mortal"],
        "resposta": "político"
    },
    {
        "pergunta": "Qual é o livro mais famoso de Maquiavel?",
        "opcoes": ["O Leviatã", "A República", "O Príncipe", "O Contrato Social"],
        "resposta": "O Príncipe"
    },
    {
        "pergunta": "Quem disse que 'Deus está morto'?",
        "opcoes": ["Nietzsche", "Freud", "Kant", "Epicuro"],
        "resposta": "Nietzsche"
    },
    {
        "pergunta": "Para qual filósofo o conhecimento vem da experiência?",
        "opcoes": ["Platão", "Kant", "Hume", "Agostinho"],
        "resposta": "Hume"
    },
    {
        "pergunta": "Qual filósofo desenvolveu a ideia das 'Mônadas'?",
        "opcoes": ["Spinoza", "Leibniz", "Locke", "Kant"],
        "resposta": "Leibniz"
    },
    {
        "pergunta": "Para Leibniz, vivemos em qual tipo de mundo?",
        "opcoes": [
            "O pior dos mundos possíveis",
            "Um mundo sem propósito",
            "O melhor dos mundos possíveis",
            "Um mundo dominado pelo acaso"
        ],
        "resposta": "O melhor dos mundos possíveis"
    },
    {
        "pergunta": "Leibniz foi um dos criadores de qual invenção matemática?",
        "opcoes": ["O cálculo diferencial", "A lógica simbólica", "O empirismo", "O método cartesiano"],
        "resposta": "O cálculo diferencial"
    },
    {
        "pergunta": "Qual filósofo acreditava que 'as mônadas não têm janelas'?",
        "opcoes": ["Leibniz", "Hume", "Spinoza", "Descartes"],
        "resposta": "Leibniz"
    },
    {
        "pergunta": "Qual filósofo afirmava que 'tudo que existe tem uma razão suficiente'?",
        "opcoes": ["Kant", "Leibniz", "Aristóteles", "Comte"],
        "resposta": "Leibniz"
    }
]

# ----------------------------------------------------------
# Funções do jogo
# ----------------------------------------------------------

def apresentar_pergunta(pergunta):
    """Mostra a pergunta e as opções."""
    print("\n" + pergunta["pergunta"])
    for i, opcao in enumerate(pergunta["opcoes"], start=1):
        print(f" {i}) {opcao}")

def verificar_resposta(pergunta, escolha):
    """Confere se o usuário acertou a resposta."""
    correta = pergunta["resposta"]
    if escolha.lower() == correta.lower():
        print("Correto!")
        return True
    else:
        print(f"Errado! A resposta certa era: {correta}.")
        return False

def introducao():
    """Tela inicial do jogo."""
    print("=============================================")
    print("           BEM-VINDO AO QUIZ FILOSÓFICO      ")
    print("=============================================")
    print("Responda as perguntas e veja o quanto você sabe!")
    print("Cada acerto vale 1 ponto.\n")
    time.sleep(1)

def resultado_final(pontos, total):
    """Mostra o desempenho final."""
    print("\n=============================================")
    print("                 RESULTADO                   ")
    print("=============================================")
    print(f"Você acertou {pontos} de {total} perguntas.")

    if pontos == total:
        print("Excelente! Você domina a filosofia como um verdadeiro Leibniz.")
    elif pontos >= total * 0.7:
        print("Muito bom! Seu raciocínio filosófico está afiado.")
    elif pontos >= total * 0.4:
        print("Razoável. Falta ler mais um pouco de metafísica e lógica.")
    else:
        print("A caverna de Platão ainda te espera...")

# ----------------------------------------------------------
# Programa principal
# ----------------------------------------------------------

def main():
    introducao()
    
    # Embaralha a ordem das perguntas pra não ficar repetitivo
    random.shuffle(perguntas)
    
    pontos = 0
    total = len(perguntas)

    for pergunta in perguntas:
        apresentar_pergunta(pergunta)
        
        try:
            escolha_num = int(input("\nEscolha a opção (1-4): "))
            if escolha_num < 1 or escolha_num > len(pergunta["opcoes"]):
                print("Opção inválida. Pulando pergunta.")
                continue
        except ValueError:
            print("Digite apenas números!")
            continue

        escolha_texto = pergunta["opcoes"][escolha_num - 1]
        if verificar_resposta(pergunta, escolha_texto):
            pontos += 1
        
        time.sleep(1)  # pausa leve pra deixar o jogo mais natural

    resultado_final(pontos, total)

# ----------------------------------------------------------
# Início do jogo
# ----------------------------------------------------------

if __name__ == "__main__":
    main()
