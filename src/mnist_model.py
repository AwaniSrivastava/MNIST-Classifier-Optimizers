# MNIST Handwritten Digit Classifier with Optimizers & Regularization
import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F
from torchvision import datasets, transforms
from torch.utils.data import DataLoader
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, accuracy_score
import numpy as np

# -------------------------------
# 1. Dataset
# -------------------------------
transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.5,), (0.5,))
])

train_data = datasets.MNIST(root="./data", train=True, download=True, transform=transform)
test_data = datasets.MNIST(root="./data", train=False, download=True, transform=transform)

train_loader = DataLoader(train_data, batch_size=64, shuffle=True)
test_loader = DataLoader(test_data, batch_size=1000, shuffle=False)

# -------------------------------
# 2. Model Definition
# -------------------------------
class SimpleNN(nn.Module):
    def __init__(self, init_method="xavier"):
        super(SimpleNN, self).__init__()
        self.fc1 = nn.Linear(28*28, 256)
        self.fc2 = nn.Linear(256, 128)
        self.fc3 = nn.Linear(128, 10)
        self.dropout = nn.Dropout(0.3)  # dropout for regularization
        
        # Weight initialization
        if init_method == "xavier":
            nn.init.xavier_uniform_(self.fc1.weight)
            nn.init.xavier_uniform_(self.fc2.weight)
        elif init_method == "he":
            nn.init.kaiming_uniform_(self.fc1.weight, nonlinearity='relu')
            nn.init.kaiming_uniform_(self.fc2.weight, nonlinearity='relu')

    def forward(self, x):
        x = x.view(-1, 28*28)
        x = F.relu(self.fc1(x))
        x = self.dropout(x)  # dropout applied
        x = F.relu(self.fc2(x))
        x = self.fc3(x)
        return F.log_softmax(x, dim=1)

# -------------------------------
# 3. Training Function
# -------------------------------
def train_model(optimizer_name="SGD", init_method="xavier", epochs=5, l2_reg=0.0):
    model = SimpleNN(init_method=init_method)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)

    # Loss function
    criterion = nn.CrossEntropyLoss()

    # Optimizers
    if optimizer_name == "SGD":
        optimizer = optim.SGD(model.parameters(), lr=0.01, weight_decay=l2_reg)
    elif optimizer_name == "Adam":
        optimizer = optim.Adam(model.parameters(), lr=0.001, weight_decay=l2_reg)
    elif optimizer_name == "AdaGrad":
        optimizer = optim.Adagrad(model.parameters(), lr=0.01, weight_decay=l2_reg)
    else:
        raise ValueError("Unknown optimizer")

    train_losses, test_accuracies = [], []

    for epoch in range(epochs):
        model.train()
        running_loss = 0
        for data, target in train_loader:
            data, target = data.to(device), target.to(device)

            optimizer.zero_grad()
            output = model(data)
            loss = criterion(output, target)
            loss.backward()
            optimizer.step()

            running_loss += loss.item()
        train_losses.append(running_loss/len(train_loader))

        # Evaluate on test data
        model.eval()
        correct, total = 0, 0
        all_preds, all_labels = [], []
        with torch.no_grad():
            for data, target in test_loader:
                data, target = data.to(device), target.to(device)
                output = model(data)
                _, preds = torch.max(output, 1)
                correct += (preds == target).sum().item()
                total += target.size(0)
                all_preds.extend(preds.cpu().numpy())
                all_labels.extend(target.cpu().numpy())
        
        acc = 100 * correct / total
        test_accuracies.append(acc)
        print(f"Epoch {epoch+1}/{epochs}, Loss={running_loss:.4f}, Test Acc={acc:.2f}%")
    
    return model, train_losses, test_accuracies, all_preds, all_labels

# -------------------------------
# 4. Run Experiments
# -------------------------------
results = {}
optimizers = ["SGD", "Adam", "AdaGrad"]

for opt in optimizers:
    print(f"\nTraining with {opt} Optimizer...")
    model, losses, accs, preds, labels = train_model(optimizer_name=opt, init_method="he", epochs=5, l2_reg=1e-4)
    results[opt] = {"losses": losses, "accs": accs, "preds": preds, "labels": labels}

# -------------------------------
# 5. Plot Results
# -------------------------------
plt.figure(figsize=(10,5))
for opt in optimizers:
    plt.plot(results[opt]["accs"], label=opt)
plt.xlabel("Epochs")
plt.ylabel("Test Accuracy (%)")
plt.title("Optimizer Comparison")
plt.legend()
plt.show()
plt.savefig("results/optimizer_comparison.png")

# Confusion Matrix for Adam (best optimizer usually)
cm = confusion_matrix(results["Adam"]["labels"], results["Adam"]["preds"])
plt.figure(figsize=(8,6))
sns.heatmap(cm, annot=False, cmap="Blues")
plt.title("Confusion Matrix (Adam Optimizer)")
plt.xlabel("Predicted")
plt.ylabel("True")
plt.show()
plt.savefig("results/confusion_matrix.png")