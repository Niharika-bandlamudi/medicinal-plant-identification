import os
import torch

from model import HybridQuantumEfficientNet


# ============================================================
# SETTINGS
# ============================================================

NUM_CLASSES = 40
N_QUBITS = 8

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "hybrid_quantum_efficientnetb3_final.pth"
)

DEVICE = torch.device("cpu")


# ============================================================
# 40 CLASS NAMES
# ============================================================

CLASS_NAMES = [
    "Aloevera",
    "Amla",
    "Amruta_Balli",
    "Arali",
    "Ashoka",
    "Ashwagandha",
    "Avacado",
    "Bamboo",
    "Basale",
    "Betel",
    "Betel_Nut",
    "Brahmi",
    "Castor",
    "Curry_Leaf",
    "Doddapatre",
    "Ekka",
    "Ganike",
    "Gauva",
    "Geranium",
    "Henna",
    "Hibiscus",
    "Honge",
    "Insulin",
    "Jasmine",
    "Lemon",
    "Lemon_grass",
    "Mango",
    "Mint",
    "Nagadali",
    "Neem",
    "Nithyapushpa",
    "Nooni",
    "Pappaya",
    "Pepper",
    "Pomegranate",
    "Raktachandini",
    "Rose",
    "Sapota",
    "Tulasi",
    "Wood_sorel"
]


# ============================================================
# CHECK MODEL FILE
# ============================================================

print("========================================")
print("Hybrid Quantum Medicinal Plant Model")
print("========================================")

print()
print("Checking model file...")

if not os.path.exists(MODEL_PATH):
    print()
    print("ERROR: Model file not found!")
    print()
    print("Expected file:")
    print(MODEL_PATH)
    print()
    print("Make sure this file exists inside Backend:")
    print("hybrid_quantum_efficientnetb3_final.pth")
    raise FileNotFoundError(MODEL_PATH)

print("Model file found:")
print(MODEL_PATH)


# ============================================================
# CREATE MODEL
# ============================================================

print()
print("Creating Hybrid Quantum EfficientNet-B3 model...")

model = HybridQuantumEfficientNet(
    num_classes=NUM_CLASSES,
    n_qubits=N_QUBITS
)

model = model.to(DEVICE)


# ============================================================
# LOAD TRAINED WEIGHTS
# ============================================================

print()
print("Loading trained weights...")

state_dict = torch.load(
    MODEL_PATH,
    map_location=DEVICE
)

model.load_state_dict(
    state_dict,
    strict=True
)


# ============================================================
# EVALUATION MODE
# ============================================================

model.eval()


# ============================================================
# SUCCESS MESSAGE
# ============================================================

print()
print("========================================")
print("MODEL LOADED SUCCESSFULLY!")
print("========================================")

print()
print("Device:", DEVICE)
print("Number of classes:", NUM_CLASSES)
print("Number of qubits:", N_QUBITS)

print()
print("Classes:")

for index, class_name in enumerate(CLASS_NAMES):
    print(f"{index}: {class_name}")

print()
print("Everything is ready.")
print("The .pth model is successfully connected")
print("to the Hybrid Quantum EfficientNet-B3 architecture.")
print()