from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt


def oracle_constante(number_qubits):
    """
    f(x)=0 para todas las entradas
    """

    constant_oracle = QuantumCircuit(
        number_qubits + 1
    )

    return constant_oracle


def oracle_balanceada(number_qubits):
    """
    Oráculo balanceado usando CNOT
    """

    balanced_oracle = QuantumCircuit(
        number_qubits + 1
    )

    for qubit_index in range(
        number_qubits
    ):

        balanced_oracle.cx(
            qubit_index,
            number_qubits
        )

    return balanced_oracle


def deutsch_jozsa_experiment(
        oracle_circuit,
        number_qubits,
        label,
        shots=1024):

    dj_circuit = QuantumCircuit(
        number_qubits + 1,
        number_qubits
    )

    # ancilla -> |1>
    dj_circuit.x(
        number_qubits
    )

    # superposición
    dj_circuit.h(
        range(number_qubits + 1)
    )

    # aplicar oráculo
    dj_circuit.compose(
        oracle_circuit,
        inplace=True
    )

    # interferencia
    dj_circuit.h(
        range(number_qubits)
    )

    # medición
    dj_circuit.measure(
        range(number_qubits),
        range(number_qubits)
    )

    simulator = AerSimulator()

    compiled_circuit = transpile(
        dj_circuit,
        simulator
    )

    counts = simulator.run(
        compiled_circuit,
        shots=shots
    ).result().get_counts()

    print(
        f"\nResultados {label}\n"
    )

    print(
        counts
    )

    figure = plot_histogram(
        counts
    )

    figure.savefig(
        f"capturas/{label}.png",
        dpi=200
    )

    plt.close()

    return counts


if __name__ == "__main__":

    qubits = 2

    constant_counts = deutsch_jozsa_experiment(
        oracle_constante(
            qubits
        ),
        qubits,
        "dj_constant"
    )

    balanced_counts = deutsch_jozsa_experiment(
        oracle_balanceada(
            qubits
        ),
        qubits,
        "dj_balanced"
    )

    assert list(
        constant_counts.keys()
    ) == ["00"], \
        "ERROR: constante no produjo 00"

    assert "00" not in balanced_counts, \
        "ERROR: balanceada produjo 00"

    print(
        "\nDeutsch-Jozsa verificado correctamente\n"
    )
