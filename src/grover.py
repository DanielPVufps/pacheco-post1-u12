from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt


def build_oracle(target_state):

    oracle = QuantumCircuit(2)

    # Aplicar X donde hay ceros
    for index, bit in enumerate(target_state):

        if bit == "0":

            oracle.x(index)

    # Marcar estado objetivo
    oracle.cz(0, 1)

    # Deshacer X
    for index, bit in enumerate(target_state):

        if bit == "0":

            oracle.x(index)

    return oracle


def diffusion_operator():

    diffusion = QuantumCircuit(2)

    diffusion.h([0, 1])

    diffusion.x([0, 1])

    diffusion.cz(0, 1)

    diffusion.x([0, 1])

    diffusion.h([0, 1])

    return diffusion


def grover_experiment(
        target_state,
        shots=1024):

    grover_circuit = QuantumCircuit(
        2,
        2
    )

    # Superposición uniforme
    grover_circuit.h(
        [0, 1]
    )

    # Oráculo
    grover_circuit.compose(
        build_oracle(
            target_state
        ),
        inplace=True
    )

    # Difusión
    grover_circuit.compose(
        diffusion_operator(),
        inplace=True
    )

    # Medición
    grover_circuit.measure(
        [0, 1],
        [0, 1]
    )

    simulator = AerSimulator()

    compiled_circuit = transpile(
        grover_circuit,
        simulator
    )

    counts = simulator.run(
        compiled_circuit,
        shots=shots
    ).result().get_counts()

    print(
        f"\nTarget state: {target_state}"
    )

    print(
        counts
    )

    # Qiskit invierte orden de bits
    expected_measurement = target_state[::-1]

    probability = counts.get(
        expected_measurement,
        0
    ) / shots

    print(
        f"Expected measurement: "
        f"{expected_measurement}"
    )

    print(
        f"Probability: "
        f"{probability:.4f}"
    )

    assert probability > 0.90, \
        "Probabilidad insuficiente"

    histogram = plot_histogram(
        counts
    )

    histogram.savefig(
        f"capturas/grover_{target_state}.png",
        dpi=200
    )

    plt.close()

    return counts


if __name__ == "__main__":

    targets = [

        "00",
        "01",
        "10",
        "11"

    ]

    for target in targets:

        grover_experiment(
            target
        )

    print(
        "\nGrover verificado correctamente\n"
    )
