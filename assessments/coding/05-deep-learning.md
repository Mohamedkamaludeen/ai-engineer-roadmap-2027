# Practical tasks — Module 05: Deep Learning

Solutions and explanations: `assessments/answer-keys/coding/05-deep-learning.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. A two-layer network with hand-written gradients

*Coding challenge · Intermediate · Learning: backpropagation and optimisation*

Needs: numpy

Folder: `assessments/coding/exercises/05-deep-learning/p01_a_two_layer_network/`

**Problem**

Implement a network `input → tanh(hidden) → softmax` in NumPy. Write `forward(params, X)` returning `(hidden, probabilities)`, `loss(params, X, y)` returning mean cross-entropy, and `grads(params, X, y)` returning a dictionary with the same keys as `params` (`W1`, `b1`, `W2`, `b2`).

**Input**

`params` is a dictionary: W1 (d, h), b1 (h,), W2 (h, c), b2 (c,). X has shape (n, d); y is an integer vector of shape (n,).

**Constraints**

- NumPy only, no autograd
- Use a numerically stable softmax
- Gradients must match finite differences to 1e-6

**Starter code**

```python
import numpy as np


def init(d, h, c, seed=0):
    rng = np.random.default_rng(seed)
    return {"W1": rng.normal(0, 0.5, (d, h)), "b1": np.zeros(h),
            "W2": rng.normal(0, 0.5, (h, c)), "b2": np.zeros(c)}


def forward(params, X):
    raise NotImplementedError


def loss(params, X, y):
    raise NotImplementedError


def grads(params, X, y):
    raise NotImplementedError
```

**Demo program**

```python
xs, ys = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float), np.array([0, 1, 1, 0])
params = init(2, 8, 2, seed=3)
print("start loss below 1.5:", loss(params, xs, ys) < 1.5)
for step in range(2000):
    for name, g in grads(params, xs, ys).items():
        params[name] -= 0.5 * g
print("final loss below 0.01:", loss(params, xs, ys) < 0.01)
print("predictions:", forward(params, xs)[1].argmax(axis=1))
```

**Expected output of the demo**

```text
start loss below 1.5: True
final loss below 0.01: True
predictions: [0 1 1 0]
```

**Edge cases**

- Very large logits must not overflow
- All-zero weights give a loss of ln(classes)

**Validation criteria**

- [ ] All tests pass
- [ ] You can draw the graph and label each local gradient

## 2. A complete PyTorch training loop

*Coding challenge · Intermediate · PyTorch fundamentals*

Needs: torch

Folder: `assessments/coding/exercises/05-deep-learning/p02_a_complete_pytorch/`

**Problem**

Write `train(model, X, y, epochs, batch_size, lr, seed)` that trains with AdamW and cross-entropy on shuffled mini-batches and returns a list of mean training losses per epoch. Write `accuracy(model, X, y)` that evaluates in eval mode without gradients and leaves the model in the mode it was in.

**Input**

An `nn.Module` returning logits, a float tensor X, and an integer tensor y.

**Constraints**

- Use `TensorDataset` and `DataLoader` with a seeded generator
- The epoch loss is weighted by batch size
- No gradient tracking in evaluation

**Starter code**

```python
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset


def train(model, X, y, epochs=20, batch_size=32, lr=1e-2, seed=0):
    raise NotImplementedError


def accuracy(model, X, y):
    raise NotImplementedError
```

**Demo program**

```python
torch.manual_seed(0)
X = torch.randn(400, 2)
y = (X[:, 0] * X[:, 1] > 0).long()
model = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 2))
before = accuracy(model, X, y)
history = train(model, X, y, epochs=40)
print("epochs:", len(history))
print("loss fell by more than half:", history[-1] < history[0] / 2)
print("accuracy improved to above 0.95:", before < 0.95 < accuracy(model, X, y))
```

**Expected output of the demo**

```text
epochs: 40
loss fell by more than half: True
accuracy improved to above 0.95: True
```

**Edge cases**

- Last batch smaller than the others
- Model containing dropout
- Evaluation must not leave the model in eval mode

**Validation criteria**

- [ ] All tests pass
- [ ] You can write the loop again from memory tomorrow

## 3. Convolution arithmetic and parameter counting

*Coding challenge · Beginner · Architectures and transfer*

Folder: `assessments/coding/exercises/05-deep-learning/p03_convolution/`

**Problem**

Write `conv_out(size, kernel, stride, padding)` for one spatial dimension and `summarise(input_shape, layers)` where `input_shape` is `(channels, height, width)`. Supported layers: `("conv", out_channels, kernel, stride, padding)`, `("pool", kernel)` (stride equals kernel), `("flatten",)` and `("linear", out_features)`. Return a list of `(name, output_shape, parameters)`.

**Input**

A shape tuple and a list of layer tuples.

**Constraints**

- Conv and linear layers have biases
- Raise `ValueError` if a spatial size falls below 1 or if `linear` is applied before `flatten`

**Starter code**

```python
def conv_out(size, kernel, stride=1, padding=0):
    raise NotImplementedError


def summarise(input_shape, layers):
    raise NotImplementedError
```

**Demo program**

```python
layers = [("conv", 32, 3, 1, 1), ("pool", 2), ("conv", 64, 3, 1, 1), ("pool", 2), ("flatten",), ("linear", 10)]
total = 0
for name, shape, params in summarise((3, 32, 32), layers):
    total += params
    print(f"{name:8}{str(shape):16}{params:>8,}")
print(f"total {total:,}")
```

**Expected output of the demo**

```text
conv    (32, 32, 32)         896
pool    (32, 16, 16)           0
conv    (64, 16, 16)      18,496
pool    (64, 8, 8)             0
flatten (4096,)                0
linear  (10,)             40,970
total 60,362
```

**Edge cases**

- Kernel larger than the input
- Linear layer before flatten

**Validation criteria**

- [ ] All tests pass
- [ ] You can compute the demo table on paper

## 4. Autograd surprises

*Output prediction · Intermediate · PyTorch fundamentals*

Needs: torch

Folder: `assessments/coding/exercises/05-deep-learning/p04_autograd_surprises/`

**Problem**

Predict every line, then run it.

**Program**

```python
import torch
from torch import nn

w = torch.tensor(3.0, requires_grad=True)
(w * 2).backward()
(w * 2).backward()
print(w.grad.item())

x = torch.ones(2, 3)
y = x.view(3, 2)
y[0, 0] = 5
print(x[0, 0].item())


class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.a = nn.Linear(4, 4)
        self.hidden = [nn.Linear(4, 4) for _ in range(3)]


print(sum(p.numel() for p in Net().parameters()))

drop = nn.Dropout(0.5)
drop.eval()
print(drop(torch.ones(4)).tolist())

with torch.no_grad():
    z = w * 5
print(z.requires_grad)
```

**Validation criteria**

- [ ] At least four lines predicted correctly
- [ ] You can fix the module so that it reports 80 parameters

## 5. A loop with five bugs

*Debugging exercise · Intermediate · Making training work*

Needs: torch

Folder: `assessments/coding/exercises/05-deep-learning/p05_a_loop_with_five/`

**Problem**

This model should reach over 95% accuracy on an easy problem. It stays near chance. There are five defects in the model and loop. Find them all.

**Program**

```python
import torch
from torch import nn


def run():
    torch.manual_seed(0)
    X = torch.randn(512, 10)
    y = (X[:, :5].sum(dim=1) > 0).long()
    model = nn.Sequential(nn.Linear(10, 32), nn.Linear(32, 2), nn.Softmax(dim=0))
    optimizer = torch.optim.SGD(model.parameters(), lr=10.0)
    criterion = nn.CrossEntropyLoss()
    for epoch in range(30):
        order = torch.randperm(512)
        for i in range(0, 512, 64):
            batch = X[order[i:i + 64]]
            target = y[i:i + 64]
            loss = criterion(model(batch), target)
            loss.backward()
            optimizer.step()
    with torch.no_grad():
        return (model(X).argmax(dim=1) == y).float().mean().item()


if __name__ == "__main__":
    print(run())
```

**Validation criteria**

- [ ] Test passes
- [ ] All five defects named with their symptom

## 6. Transfer learning experiment report

*Implementation task · Intermediate · Architectures and transfer*

**Problem**

Take any pretrained image model and a small dataset of your own (at least 3 classes and 60 images per class). Compare a frozen backbone with a new head, the last block unfrozen, and training a small CNN from scratch. Report accuracy with a confidence interval, training time, and five misclassified examples.

**Expected result**

A one-page report with a table of three runs, learning curves, error examples and a recommendation that considers cost.

**Validation criteria**

- [ ] Same test set for all three runs
- [ ] Intervals reported
- [ ] Preprocessing matches the pretrained model
- [ ] Recommendation includes cost

## 7. The expensive training job

*Scenario · Advanced · Hardware and efficiency*

**Problem**

A job on a rented 8-GPU machine takes 40 hours. GPU utilisation averages 35%, memory use is 60%, and the dataset is 12 million small JPEG files on network storage. The team asks for a larger machine. What do you recommend?

**Expected result**

An evidence-led argument that the bottleneck is input, a measurement plan and ordered fixes with expected effect.

**Validation criteria**

- [ ] Rejects the bigger machine with evidence
- [ ] Constant-batch experiment proposed
- [ ] At least three ordered fixes
- [ ] Re-measurement after each change

## 8. Build, fine-tune or call an API?

*Design decision · Intermediate · Architectures and transfer*

**Problem**

A retailer needs to detect 12 kinds of shelf problems from store photos: 3,000 labelled images, 20,000 new photos a day, results within 10 minutes, and no photos may leave the company's cloud account. Compare a vision-language model through an API, a fine-tuned pretrained detector and a CNN from scratch.

**Expected result**

A comparison on data needs, privacy, cost at volume, accuracy control and maintenance, with a recommendation and a validation step.

**Validation criteria**

- [ ] Privacy constraint handled
- [ ] Cost at 20,000 images a day considered
- [ ] Split by store
- [ ] Role for human review or uncertainty
