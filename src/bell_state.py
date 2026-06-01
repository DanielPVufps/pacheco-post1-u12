from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt


def bell_state_experiment(shots=1024):
    """
    Construye el estado de Bell |Φ+>
    y verifica correlación cuántica.
    """

    # Crear circuito: 2 qubits, 2 bits clásicos
    bell_circuit = QuantumCircuit(2, 2)

    # Superposición
    bell_circuit.h(0)

    # Entrelazamiento
    bell_circuit.cx(0, 1)

    # Medición
    bell_circuit.measure([0, 1], [0, 1])

    simulator = AerSimulator()

    compiled_circuit = transpile(
        bell_circuit,
        simulator
    )

    job = simulator.run(
        compiled_circuit,
        shots=shots
    )

    counts = job.result().get_counts()

    print("\nResultados Bell State\n")

    for state, count in sorted(counts.items()):

        percentage = count / shots * 100

        print(
            f"|{state}> -> "
            f"{count} "
            f"({percentage:.2f}%)"
        )

    assert "01" not in counts, \
        "ERROR: apareció 01"

    assert "10" not in counts, \
        "ERROR: apareció 10"

    print("\nCorrelación cuántica verificada\n")

    figure = plot_histogram(
        counts
    )

    figure.savefig(
        "capturas/bell_histogram.png",
        dpi=200
    )

    print(
        "\nHistograma guardado en:"
        "\ncapturas/bell_histogram.png"
    )

    print("\nCircuito:\n")

    print(
        bell_circuit.draw()
    )

    plt.close()

    return counts


if __name__ == "__main__":

    bell_state_experiment()
