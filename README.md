<<<<<<< HEAD
# MNIST Handwritten Digit Classifier 🚀

This project compares different **optimizers (SGD, Adam, AdaGrad)**, **regularization techniques (L2, dropout, early stopping)**, and **initialization methods (Xavier, He)** on the MNIST dataset.

## 📂 Project Structure
- `src/mnist_model.py` → main PyTorch code
- `report/MNIST_Project_Report.docx` → report template
- `results/` → graphs, confusion matrix
- `requirements.txt` → dependencies

## ⚡ How to Run
```bash
pip install -r requirements.txt
python src/mnist_model.py
=======
``` ## REsult
100.0%
100.0%
100.0%
100.0%

Training with SGD Optimizer...
Epoch 1/5, Loss=737.0066, Test Acc=89.99%
Epoch 2/5, Loss=372.3847, Test Acc=91.70%
Epoch 3/5, Loss=308.9118, Test Acc=92.53%
Epoch 4/5, Loss=267.0894, Test Acc=93.61%
Epoch 5/5, Loss=240.3608, Test Acc=94.26%

Training with Adam Optimizer...
Epoch 1/5, Loss=362.7646, Test Acc=94.78%
Epoch 2/5, Loss=195.7571, Test Acc=96.13%
Epoch 3/5, Loss=163.2452, Test Acc=96.01%
Epoch 4/5, Loss=142.0450, Test Acc=96.66%
Epoch 5/5, Loss=130.2486, Test Acc=96.73%

Training with AdaGrad Optimizer...
Epoch 1/5, Loss=405.9473, Test Acc=93.37%
Epoch 2/5, Loss=230.2769, Test Acc=94.64%
Epoch 3/5, Loss=191.8696, Test Acc=95.60%
Epoch 4/5, Loss=168.2773, Test Acc=95.94%
Epoch 5/5, Loss=154.7536, Test Acc=96.30%

C:\Users\awani\OneDrive\Desktop\My doc\Deep Learning\Handwritten>
Epoch 3/5, Loss=163.2452, Test Acc=96.01%
Epoch 4/5, Loss=142.0450, Test Acc=96.66%
Epoch 5/5, Loss=130.2486, Test Acc=96.73%

Training with AdaGrad Optimizer...
Epoch 1/5, Loss=405.9473, Test Acc=93.37%
Epoch 2/5, Loss=230.2769, Test Acc=94.64%
Epoch 3/5, Loss=191.8696, Test Acc=95.60%
Epoch 3/5, Loss=163.2452, Test Acc=96.01%
Epoch 4/5, Loss=142.0450, Test Acc=96.66%
Epoch 5/5, Loss=130.2486, Test Acc=96.73%

Training with AdaGrad Optimizer...
Epoch 1/5, Loss=405.9473, Test Acc=93.37%
Epoch 3/5, Loss=163.2452, Test Acc=96.01%
Epoch 4/5, Loss=142.0450, Test Acc=96.66%
Epoch 5/5, Loss=130.2486, Test Acc=96.73%

Training with AdaGrad Optimizer...
Epoch 3/5, Loss=163.2452, Test Acc=96.01%
Epoch 4/5, Loss=142.0450, Test Acc=96.66%
Epoch 5/5, Loss=130.2486, Test Acc=96.73%

Epoch 3/5, Loss=163.2452, Test Acc=96.01%
Epoch 4/5, Loss=142.0450, Test Acc=96.66%
Epoch 5/5, Loss=130.2486, Test Acc=96.73%
Epoch 3/5, Loss=163.2452, Test Acc=96.01%
Epoch 4/5, Loss=142.0450, Test Acc=96.66%
Epoch 5/5, Loss=130.2486, Test Acc=96.73%
Epoch 3/5, Loss=163.2452, Test Acc=96.01%
Epoch 4/5, Loss=142.0450, Test Acc=96.66%
Epoch 3/5, Loss=163.2452, Test Acc=96.01%
Epoch 3/5, Loss=163.2452, Test Acc=96.01%
Epoch 3/5, Loss=163.2452, Test Acc=96.01%
Epoch 4/5, Loss=142.0450, Test Acc=96.66%
Epoch 4/5, Loss=142.0450, Test Acc=96.66%
Epoch 5/5, Loss=130.2486, Test Acc=96.73%

Training with AdaGrad Optimizer...
Training with AdaGrad Optimizer...
Epoch 1/5, Loss=405.9473, Test Acc=93.37%
Epoch 1/5, Loss=405.9473, Test Acc=93.37%
Epoch 2/5, Loss=230.2769, Test Acc=94.64%
Epoch 3/5, Loss=191.8696, Test Acc=95.60%
Epoch 4/5, Loss=168.2773, Test Acc=95.94%
Epoch 5/5, Loss=154.7536, Test Acc=96.30%
```
## Comprision Table
✅ Suggested Table for README / Report
Optimizer	Final Test Accuracy	Notes
SGD	94.26%	Slow learning, weaker convergence
Adam	96.73%	Best performance, fast convergence
AdaGrad	96.30%	Good, but slightly below Adam