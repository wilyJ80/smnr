---
title: "O Problema da Árvore de Steiner"
subtitle: "Teoria, Algoritmos e Infraestrutura de Baixo Nível"
author: "Caliel, Leticia, Victor"
date: "14 de julho, 2026"
institute: "UNEB - Sistemas de Informação"
theme: "metropolis"
aspectratio: 169
section-titles: true
---

# Introdução

## O Desafio da Conectividade Eficiente
- Em grafos, conectar pontos é fácil.
- Conectar pontos com o **mínimo de recurso** é o desafio.
- O Problema da Árvore de Steiner (STP) vai além da Árvore Geradora Mínima (MST).
- **Objetivo:** Encontrar o caminho mais curto que conecta um subconjunto de nós, permitindo a adição de pontos extras.

# Parte 1: A Lógica e a Formalização 

## Definição Matemática
- **Dado:** Um grafo não direcionado $G = (V, E)$ com pesos nas arestas.
- **Terminais ($S \subseteq V$):** O subconjunto de nós que *precisam* ser conectados.
- **Nós de Steiner:** Nós em $V \setminus S$ que podem ser usados para reduzir o custo total.
- **Árvore de Steiner:** Uma árvore que contém todos os terminais em $S$.

# MST vs. Árvore de Steiner
- **MST (Árvore Geradora Mínima):**
    - Conecta **todos** os nós do grafo original.
    - Não permite nós novos.
- **Árvore de Steiner:**
    - Conecta apenas os **terminais**.
    - Otimiza a topologia inserindo "junções" (Pontos de Steiner).

# MST vs. Árvore de Steiner
- **Visualização:**
    ![](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTcJmxn3Tp5yqd7fcoy3Anl9_YIT5jYvhtCCcEDxCmPEQyBATyvEf60sX8&s=10)
    - *Exemplo de 3 pontos: A MST usa dois lados do triângulo; Steiner usa ponto central*

# A Geometria de Steiner
- **O Ponto de Fermat-Torricelli:**
    - Em um triângulo onde nenhum ângulo excede 120°, o ponto de Steiner ideal forma ângulos de exatos **120°** entre as arestas.
- **Propriedade Crucial:**
    - O número máximo de pontos de Steiner em uma árvore ótima com $n$ terminais é $n-2$.

# Parte 2: Core Algorítmico e Complexidade 

## A Parede da Complexidade
- O STP é **NP-difícil** (um dos 21 problemas de Karp).
- Diferente da MST (Kruskal/Prim em tempo quase linear), não existe algoritmo polinomial conhecido para a solução exata global.
- **Instâncias Grandes:** Tornam-se computacionalmente intratáveis rapidamente.

# Abordagens de Resolução
1. **Algoritmos Exatos:**
    - Programação Dinâmica (Algoritmo de Dreyfus-Wagner).
    - Complexidade Exponencial de $O(3^k \cdot v + 2^k \cdot v^2 + v \cdot (v + e) \cdot \log(v))$: Úteis apenas para poucos terminais.
2. **Heurísticas e Aproximações:**
    - Necessárias para sistemas reais e grafos gigantes.

# O Algoritmo de Aproximação (Fator 2)
- **Passo a Passo:**
    1. Calcular o **Fecho Métrico** entre todos os terminais (menores caminhos).
    2. Construir uma **MST** apenas com esses terminais no fecho métrico.
    3. Mapear as arestas da MST de volta para os caminhos originais do grafo.
    4. Remover arestas redundantes (ciclos).
- **Resultado:** A solução encontrada nunca será pior que o dobro (2x) da solução ótima.

#
![Etapas da heurística](./images/heuristica.png)

# Comparativo de Algoritmos

- **Brute Force:** inviável para instâncias médias.
- **Dreyfus–Wagner:** ótimo, mas exponencial no número de terminais.
- **KMB:** aproximação com boa escalabilidade.
- **Greedy:** rápido, porém sem garantia de aproximação.

# Comparativo de Algoritmos
![Algoritmos](./images/plot.png)

# Parte 3: Engenharia, VLSI e Infraestrutura 

## Steiner no Coração do Hardware (VLSI)
- **Very Large Scale Integration (VLSI):** Design de microchips com bilhões de transistores.
- **Roteamento de Sinais:** Ligar células lógicas consumindo o mínimo de trilhas de cobre/alumínio.
- **Por que Steiner?**
    - Minimizar o **metal total** reduz o custo de fabricação.
    - Diminuir a **capacitância parasita** e o **delay de clock** (sinais chegam mais rápido).

# Redes de Sensores e IoT
![Sensor Network Topology](./images/iot.png)

# O "Trade-off" da Engenharia
- **Pragmatismo vs. Perfeição:**
    - Em um compilador de silício, não esperamos 10 horas para achar a árvore perfeita.
    - Usamos **Heurísticas Retilíneas (Manhattan Distance)**: as trilhas só podem ser horizontais ou verticais.
- **Conclusão de Engenharia:** A Árvore de Steiner não é apenas um teorema; é a métrica que viabiliza o baixo consumo de energia no seu smartphone.

# Conclusão
- **Motivação** 
- **Dificuldade 'NP' e seus impactos** 
- **Contornando a complexidade** 
- **Aplicação** 

# Referências
- HWANG, F. K. *The Steiner Tree Problem*.
- A fast algorithm for Steiner trees. Disponível em: http://aturing.umcs.maine.edu/~markov/SteinerTrees.pdf. 
- Dreyfus-Wagner DP algorithm. Disponível em: https://codeforces.com/blog/entry/91601
