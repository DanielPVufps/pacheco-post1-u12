# Laboratorio U12 — Algoritmos Cuánticos con Qiskit

## Objetivo

Implementar y verificar experimentalmente tres algoritmos fundamentales de computación cuántica utilizando Qiskit:

- Estado de Bell
- Algoritmo Deutsch–Jozsa
- Algoritmo de Grover

El objetivo es analizar el comportamiento estadístico de los circuitos y validar experimentalmente los resultados esperados de cada algoritmo.

---

# Entorno de desarrollo

Sistema utilizado:

- Ubuntu WSL2
- Python 3.14
- Qiskit 2.x
- Qiskit Aer Simulator
- Git + GitHub

Instalación:

```bash
python3 -m venv .venv

source .venv/bin/activate

pip install qiskit qiskit-aer matplotlib
```

---

# Estructura del repositorio

```text
pacheco-post1-u12/

├── README.md

├── src/
│   ├── bell_state.py
│   ├── deutsch_jozsa.py
│   └── grover.py

├── capturas/
│   ├── checkpoint1_bell.*
│   ├── checkpoint2_deutsch.*
│   ├── checkpoint3_grover.*
│   ├── bell_histogram.png
│   ├── dj_constant.png
│   ├── dj_balanced.png
│   ├── grover_00.png
│   ├── grover_01.png
│   ├── grover_10.png
│   └── grover_11.png
```

---

# 1. Estado de Bell

## Circuito utilizado

```text
     ┌───┐     ┌─┐
q0: ┤ H ├──■──┤M├──

     └───┘┌─┴─┐└╥┘
q1: ─────┤ X ├─╫─┤M

          └───┘ ║
```

Este circuito implementa:

1. Superposición mediante Hadamard

2. Entrelazamiento mediante CNOT

3. Medición final

Estado generado:

```text
|Φ+> = (|00> + |11>) / √2
```

## Resultados

| Estado | Resultado esperado |
|-------|-------|
|00|≈50%|
|11|≈50%|

Resultado obtenido:

| Estado | Frecuencia |
|-------|-------|
|00|50.49%|
|11|49.51%|

## Interpretación

La ausencia de:

```text
01

10
```

demuestra correlación cuántica y confirma la generación correcta del estado entrelazado.

---

# 2. Deutsch–Jozsa

Se implementaron:

- Oráculo constante
- Oráculo balanceado

## Resultado esperado

| Caso | Resultado esperado |
|---|---|
|Constante|000...0|
|Balanceado|Distinto de 0|

## Resultado experimental

| Caso | Resultado |
|---|---|
|Constante|00|
|Balanceado|11|

## Interpretación

El algoritmo identifica correctamente:

- función constante → salida cero

- función balanceada → salida distinta de cero

confirmando el comportamiento determinista esperado.

---

# 3. Algoritmo de Grover

Se probaron los cuatro estados objetivo:

```text
00

01

10

11
```

## Resultados experimentales

| Objetivo | Probabilidad |
|---|---|
|00|100%|
|01|100%|
|10|100%|
|11|100%|

## Interpretación

Para:

```text
N = 4
```

una sola iteración de Grover es suficiente para amplificar completamente la probabilidad del estado marcado.

Esto coincide con la teoría:

```text
√N ≈ 2

1 iteración óptima
```

---

# Capturas Checkpoint

## Checkpoint 1

capturas/checkpoint1_bell

## Checkpoint 2

capturas/checkpoint2_deutsch

## Checkpoint 3

capturas/checkpoint3_grover

---

# Comandos de ejecución

Bell:

```bash
python src/bell_state.py
```

Deutsch–Jozsa:

```bash
python src/deutsch_jozsa.py
```

Grover:

```bash
python src/grover.py
```

---

# Commits realizados

1.

```text
feat: estado de Bell con verificacion de correlacion cuantica
```

2.

```text
feat: Deutsch-Jozsa con oraculos constante y balanceado
```

3.

```text
feat: implementacion de Grover para cuatro estados objetivo
```

---

# Conclusiones

- Bell verificó entrelazamiento cuántico experimentalmente.

- Deutsch–Jozsa mostró ventaja determinista para clasificación de funciones.

- Grover amplificó correctamente estados objetivo.

- Los resultados obtenidos coinciden con la teoría cuántica esperada.
