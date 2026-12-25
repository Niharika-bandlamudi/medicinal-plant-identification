"""
VS Code side. Put this file in:  medicinal plantAI/Backend/evaluate_local.py

It does two jobs:
 1. Contains the SAME HybridEfficientNet class used in Colab (copy it into your model.py
    only if you train with USE_QUANTUM=True; for USE_QUANTUM=False your old model.py already works).
 2. Re-computes the test accuracy locally on the exact test images exported from Colab,
    proving the deployed .pth reproduces the Colab number.

Run (from the Backend folder, venv active):
    python evaluate_local.py --data-dir "C:\\path\\to\\Medicinal plant dataset" --split-csv test_split.csv
"""
import argparse, csv, json, math, os
import torch, torch.nn as nn
from PIL import Image
from torchvision import models, transforms

N_QUBITS, N_QLAYERS = 8, 3


class HybridEfficientNet(nn.Module):
    def __init__(self, num_classes, use_quantum=True, pretrained=False):
        super().__init__()
        w = models.EfficientNet_B3_Weights.IMAGENET1K_V1 if pretrained else None
        self.feature_extractor = models.efficientnet_b3(weights=w).features
        self.pool = nn.AdaptiveAvgPool2d(1)
        self.classical_branch = nn.Sequential(nn.Linear(1536, 128), nn.GELU(), nn.Dropout(0.3))
        self.use_quantum = use_quantum
        cls_in = 128
        if use_quantum:
            import pennylane as qml
            dev = qml.device("default.qubit", wires=N_QUBITS)

            @qml.qnode(dev, interface="torch", diff_method="backprop")
            def circuit(inputs, weights):
                qml.AngleEmbedding(inputs, wires=range(N_QUBITS))
                qml.StronglyEntanglingLayers(weights, wires=range(N_QUBITS))
                return [qml.expval(qml.PauliZ(w)) for w in range(N_QUBITS)]

            self.q_proj = nn.Linear(128, N_QUBITS)
            self.quantum = qml.qnn.TorchLayer(circuit, {"weights": (N_QLAYERS, N_QUBITS, 3)})
            cls_in = 128 + N_QUBITS
        self.classifier = nn.Sequential(
            nn.Linear(cls_in, 256), nn.GELU(), nn.Dropout(0.3), nn.Linear(256, num_classes))

    def forward(self, x):
        x = self.pool(self.feature_extractor(x)).flatten(1)
        h = self.classical_branch(x)
        if self.use_quantum:
            q_in = (torch.tanh(self.q_proj(h)) * math.pi).float()
            qd = next(self.quantum.parameters()).device
            q = self.quantum(q_in.to(qd)).to(h.device, h.dtype)
            h = torch.cat([h, q], dim=1)
        return self.classifier(h)


def load_model(weights, use_quantum, num_classes, device="cpu"):
    m = HybridEfficientNet(num_classes, use_quantum=use_quantum, pretrained=False)
    m.load_state_dict(torch.load(weights, map_location="cpu"))
    m.to(device).eval()
    if use_quantum:
        m.quantum.cpu()
    return m


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--weights", default="hybrid_quantum_efficientnetb3_final.pth")
    ap.add_argument("--config", default="config.json")
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--split-csv", default="test_split.csv")
    a = ap.parse_args()

    cfg = json.load(open(a.config))
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = load_model(a.weights, cfg["use_quantum"], cfg["num_classes"], device)
    tf = transforms.Compose([transforms.Resize((cfg["img_size"], cfg["img_size"])),
                             transforms.ToTensor(), transforms.Normalize(cfg["mean"], cfg["std"])])
    rows = list(csv.DictReader(open(a.split_csv)))
    correct = 0
    with torch.no_grad():
        for r in rows:
            img = Image.open(os.path.join(a.data_dir, r["path"])).convert("RGB")
            pred = model(tf(img).unsqueeze(0).to(device)).argmax(1).item()
            correct += int(pred == int(r["label"]))
    print(f"Local test accuracy: {correct / len(rows) * 100:.2f}%  ({correct}/{len(rows)})")
    print(f"Colab reported     : {cfg['test_acc_no_tta'] * 100:.2f}%  (should match within ~0.1%)")
