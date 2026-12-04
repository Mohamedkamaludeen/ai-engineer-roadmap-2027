# Solutions — Module 05: Deep Learning

## 1. A two-layer network with hand-written gradients

*Coding challenge*

**Reference solution**

```python
import numpy as np


def init(d, h, c, seed=0):
    rng = np.random.default_rng(seed)
    return {"W1": rng.normal(0, 0.5, (d, h)), "b1": np.zeros(h),
            "W2": rng.normal(0, 0.5, (h, c)), "b2": np.zeros(c)}


def forward(params, X):
    hidden = np.tanh(X @ params["W1"] + params["b1"])
    logits = hidden @ params["W2"] + params["b2"]
    logits = logits - logits.max(axis=1, keepdims=True)
    exps = np.exp(logits)
    return hidden, exps / exps.sum(axis=1, keepdims=True)


def loss(params, X, y):
    _, probs = forward(params, X)
    return float(-np.log(probs[np.arange(len(y)), y]).mean())


def grads(params, X, y):
    n = len(y)
    hidden, probs = forward(params, X)
    d_logits = probs.copy()
    d_logits[np.arange(n), y] -= 1
    d_logits /= n
    d_hidden = (d_logits @ params["W2"].T) * (1 - hidden**2)
    return {"W1": X.T @ d_hidden, "b1": d_hidden.sum(axis=0),
            "W2": hidden.T @ d_logits, "b2": d_logits.sum(axis=0)}
```

**Explanation**

The gradient at the logits is probabilities minus one-hot labels. It flows through W2 to the hidden layer, where it is multiplied by the tanh derivative (1 − tanh²). Division by n happens once, at the top. The finite-difference test proves every entry.

## 2. A complete PyTorch training loop

*Coding challenge*

**Reference solution**

```python
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset


def train(model, X, y, epochs=20, batch_size=32, lr=1e-2, seed=0):
    generator = torch.Generator().manual_seed(seed)
    loader = DataLoader(TensorDataset(X, y), batch_size=batch_size, shuffle=True, generator=generator)
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr)
    criterion = nn.CrossEntropyLoss()
    history = []
    model.train()
    for _ in range(epochs):
        total = 0.0
        for xb, yb in loader:
            optimizer.zero_grad()
            loss = criterion(model(xb), yb)
            loss.backward()
            optimizer.step()
            total += loss.item() * len(xb)
        history.append(total / len(X))
    return history


def accuracy(model, X, y):
    was_training = model.training
    model.eval()
    with torch.inference_mode():
        result = (model(X).argmax(dim=1) == y).float().mean().item()
    model.train(was_training)
    return result
```

**Explanation**

`loss.item()` detaches the number, so the graph is freed. Weighting by batch size keeps the epoch mean correct when the last batch is smaller. The evaluation helper restores the previous mode, which avoids a classic bug where training continues without dropout after the first validation.

## 3. Convolution arithmetic and parameter counting

*Coding challenge*

**Reference solution**

```python
def conv_out(size, kernel, stride=1, padding=0):
    result = (size + 2 * padding - kernel) // stride + 1
    if result < 1:
        raise ValueError(f"kernel {kernel} too large for size {size}")
    return result


def summarise(input_shape, layers):
    shape, rows = tuple(input_shape), []
    for layer in layers:
        kind, params = layer[0], 0
        if kind == "conv":
            _, out, kernel, stride, padding = layer
            channels, h, w = shape
            params = (channels * kernel * kernel + 1) * out
            shape = (out, conv_out(h, kernel, stride, padding), conv_out(w, kernel, stride, padding))
        elif kind == "pool":
            channels, h, w = shape
            shape = (channels, conv_out(h, layer[1], layer[1]), conv_out(w, layer[1], layer[1]))
        elif kind == "flatten":
            size = 1
            for n in shape:
                size *= n
            shape = (size,)
        elif kind == "linear":
            if len(shape) != 1:
                raise ValueError("flatten before linear")
            params = (shape[0] + 1) * layer[1]
            shape = (layer[1],)
        else:
            raise ValueError(f"unknown layer {kind!r}")
        rows.append((kind, shape, params))
    return rows
```

**Explanation**

Output size is floor((size + 2·padding − kernel) / stride) + 1. A convolution has kernel × kernel × input channels weights per output channel, plus one bias, whatever the image size. Most parameters of small CNNs sit in the first linear layer after flatten.

## 4. Autograd surprises

*Output prediction*

**Output**

```text
4.0
5.0
20
[1.0, 1.0, 1.0, 1.0]
False
```

**Explanation**

Gradients accumulate: 2 + 2 = 4. A view shares memory with its base, so writing to `y` changes `x`. Layers in a plain list are not registered, so only the 20 parameters of `self.a` are counted. Dropout is the identity in eval mode. Operations under `no_grad` do not track gradients.

## 5. A loop with five bugs

*Debugging exercise*

**Reference solution**

```python
import torch
from torch import nn


def run():
    torch.manual_seed(0)
    X = torch.randn(512, 10)
    y = (X[:, :5].sum(dim=1) > 0).long()
    model = nn.Sequential(nn.Linear(10, 32), nn.ReLU(), nn.Linear(32, 2))
    optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
    criterion = nn.CrossEntropyLoss()
    for epoch in range(30):
        order = torch.randperm(512)
        for i in range(0, 512, 64):
            index = order[i:i + 64]
            loss = criterion(model(X[index]), y[index])
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
    with torch.no_grad():
        return (model(X).argmax(dim=1) == y).float().mean().item()


if __name__ == "__main__":
    print("accuracy above 0.95:", run() > 0.95)
```

**Output of the corrected program**

```text
accuracy above 0.95: True
```

**Explanation**

1. Inputs use the shuffled order but targets do not, so labels are misaligned; this alone prevents learning. 2. `zero_grad` is missing. 3. The learning rate of 10 is far too high. 4. Softmax is applied before a loss that already includes it, and over the wrong dimension (across the batch). 5. There is no activation between the linear layers, so the network is only linear. Overfitting one batch would have exposed several of these in seconds.

## 6. Transfer learning experiment report

*Implementation task*

**Model answer**

Split by capture session, not by image, if several photos show the same object. Use the preprocessing that belongs to the pretrained weights. Train the head for a few epochs at about 1e-3, then unfreeze the last block at about 1e-5. Expect the frozen model to be far better than training from scratch at this data size and the unfrozen version to give a small further gain or overfit. Use bootstrap intervals because the test set is small. Read the errors: many will be mislabelled, ambiguous or cropped images, which tells you that better data is the next step.

**Explanation**

The experiment shows how much of the result comes from pretraining and gives you a template for every later fine-tuning decision.

## 7. The expensive training job

*Scenario*

**Model answer**

Utilisation of 35% means that the GPUs wait most of the time, so a larger machine would wait faster. Measure: replace the loader with a constant batch. If throughput triples, the input path is confirmed as the limit. Fixes in order: pack small files into larger shards to avoid millions of network requests, copy or cache to local SSD, raise the number of workers and enable pinned memory and prefetching, pre-resize images, and move decoding or augmentation to the GPU if the CPU is saturated. Then use the free memory for a larger batch and enable mixed precision. Expect to approach 80–90% utilisation, reducing 40 hours to roughly 15–20. Only then reconsider hardware. Add utilisation and data-wait time to the standard run dashboard.

**Explanation**

Small-file random reads over a network are a common hidden cost. Fix the cheapest bottleneck first and re-measure, because the limit moves.

## 8. Build, fine-tune or call an API?

*Design decision*

**Model answer**

Training from scratch is ruled out by the 3,000 images. A vision-language model is fastest to try, can explain its findings and needs no training, but cost per image, consistency and the privacy constraint matter; it is acceptable only if offered inside the company's cloud account. A fine-tuned detector fits the data size, runs cheaply on one GPU, gives boxes and stable scores, and keeps photos inside. Recommendation: fine-tune a pretrained detector for production, and use a vision-language model hosted inside the account to pre-label new images and to review uncertain cases. Validate by holding out whole stores, report recall per problem type and watch for seasonal changes in packaging.

**Explanation**

Constraints decide more than benchmarks: privacy, volume and label count point to the same option.
