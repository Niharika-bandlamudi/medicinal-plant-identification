# ============================================================
# HYBRID QUANTUM EFFICIENTNET-B3
# ============================================================

import math

import torch
import torch.nn as nn
import torchvision.models as models
import pennylane as qml


# ============================================================
# Quantum Configuration
# ============================================================

N_QUBITS = 8
N_QLAYERS = 3


# ============================================================
# Quantum Device
# ============================================================

qdev = qml.device(
    "default.qubit",
    wires=N_QUBITS
)


# ============================================================
# Quantum Circuit
# ============================================================

@qml.qnode(
    qdev,
    interface="torch",
    diff_method="backprop"
)
def circuit(inputs, weights):

    qml.AngleEmbedding(
        inputs,
        wires=range(N_QUBITS)
    )

    qml.StronglyEntanglingLayers(
        weights,
        wires=range(N_QUBITS)
    )

    return [
        qml.expval(
            qml.PauliZ(w)
        )
        for w in range(N_QUBITS)
    ]


# ============================================================
# Hybrid Quantum EfficientNet-B3
# ============================================================

class HybridQuantumEfficientNet(nn.Module):

    def __init__(
        self,
        num_classes,
        n_qubits=8
    ):

        super().__init__()

        self.use_quantum = True

        # ----------------------------------------------------
        # EfficientNet-B3
        # ----------------------------------------------------

        self.feature_extractor = (
            models.efficientnet_b3(
                weights=None
            ).features
        )

        self.pool = nn.AdaptiveAvgPool2d(1)

        feat_dim = 1536

        # ----------------------------------------------------
        # Classical Branch
        # 1536 -> 128
        # ----------------------------------------------------

        self.classical_branch = nn.Sequential(

            nn.Linear(
                feat_dim,
                128
            ),

            nn.GELU(),

            nn.Dropout(0.3)
        )

        # ----------------------------------------------------
        # Quantum Projection
        # 128 -> 8
        # ----------------------------------------------------

        self.q_proj = nn.Linear(
            128,
            n_qubits
        )

        # ----------------------------------------------------
        # Quantum Layer
        # ----------------------------------------------------

        self.quantum = qml.qnn.TorchLayer(
            circuit,
            {
                "weights": (
                    N_QLAYERS,
                    N_QUBITS,
                    3
                )
            }
        )

        # ----------------------------------------------------
        # Final Classifier
        # 128 + 8 = 136
        # ----------------------------------------------------

        self.classifier = nn.Sequential(

            nn.Linear(
                128 + n_qubits,
                256
            ),

            nn.GELU(),

            nn.Dropout(0.3),

            nn.Linear(
                256,
                num_classes
            )
        )

    # ========================================================
    # Forward
    # ========================================================

    def forward(self, x):

        # EfficientNet-B3
        x = self.feature_extractor(x)

        # Global Average Pooling
        x = self.pool(x)

        # Flatten
        x = x.flatten(1)

        # Classical branch
        classical_out = self.classical_branch(x)

        # ----------------------------------------------------
        # Quantum branch
        # ----------------------------------------------------

        q_input = self.q_proj(
            classical_out
        )

        q_input = (
            torch.tanh(q_input)
            * math.pi
        ).float()

        # Quantum simulator
        quantum_device = next(
            self.quantum.parameters()
        ).device

        quantum_out = self.quantum(
            q_input.to(quantum_device)
        )

        quantum_out = quantum_out.to(
            classical_out.device,
            classical_out.dtype
        )

        # ----------------------------------------------------
        # Combine classical + quantum
        # ----------------------------------------------------

        fused = torch.cat(
            [
                classical_out,
                quantum_out
            ],
            dim=1
        )

        # Final prediction
        return self.classifier(fused)