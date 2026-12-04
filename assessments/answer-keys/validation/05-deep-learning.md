# Validation answers — Module 05: Deep Learning

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Neural network fundamentals

### Neurons and layers

1. *Explain:* What happens if you stack ten linear layers without activation functions?

   **Expected:** The composition of linear maps is one linear map, so the network has no more expressive power than a single layer.

2. *Do:* Count parameters for a network 784 → 128 → 10 with biases.

   **Expected:** 784×128 + 128 + 128×10 + 10 = 101,770.

### Activation functions

1. *Explain:* Why did ReLU replace sigmoid in hidden layers?

   **Expected:** Sigmoid saturates, so its gradient is at most 0.25 and near zero at the ends, which shrinks gradients through many layers. ReLU has gradient 1 for positive inputs and is cheap.

2. *Do:* Name the output activation and loss for regression, binary classification, single-label and multi-label classification.

   **Expected:** None with MSE; sigmoid with binary cross-entropy; softmax with cross-entropy; independent sigmoids with binary cross-entropy per label.

### Forward propagation and loss functions

1. *Explain:* What should the initial cross-entropy loss be for a 10-class problem with a fresh network?

   **Expected:** About ln(10) ≈ 2.303, because predictions are roughly uniform. A very different value signals bad initialisation or a bug.

2. *Do:* Compute a forward pass by hand for input [1, 2], weights [0.5, −1], bias 1 and ReLU.

   **Expected:** 0.5 − 2 + 1 = −0.5, and ReLU gives 0.

## 2. Learning: backpropagation and optimisation

### Backpropagation

1. *Explain:* Why does training need much more memory than inference for the same model?

   **Expected:** Intermediate activations must be kept for the backward pass, and gradients plus optimiser state are stored for every parameter.

2. *Do:* Derive the gradient of softmax followed by cross-entropy with respect to the logits.

   **Expected:** It is simply predicted probabilities minus the one-hot label.

### Optimizers and schedules

1. *Explain:* How does AdamW differ from Adam with L2 regularisation?

   **Expected:** AdamW applies weight decay directly to the weights instead of through the gradient, so the decay is not rescaled by Adam's adaptive step and behaves as intended.

2. *Do:* 50,000 images, batch size 128, 10 epochs: how many optimiser steps?

   **Expected:** ceil(50,000 / 128) = 391 per epoch, so 3,910.

## 3. Making training work

### Initialisation and normalisation

1. *Explain:* Why can't all weights start at zero?

   **Expected:** Every neuron in a layer would compute the same output and receive the same gradient, so they would stay identical for ever.

2. *Do:* Run a model containing dropout and batch norm in train mode and in eval mode on one sample.

   **Expected:** Outputs differ. Train mode drops units and uses batch statistics; eval mode is deterministic and uses running averages.

### Regularisation and generalisation

1. *Explain:* What does dropout do, and what must change at inference?

   **Expected:** It randomly zeroes activations in training so units cannot rely on each other. At inference it is disabled; scaling is handled during training (inverted dropout).

2. *Do:* Train with and without augmentation on a small image set and compare the train-validation gap.

   **Expected:** Augmentation lowers training accuracy slightly and narrows the gap.

### Debugging training runs

1. *Explain:* The loss will not drop below 2.30 on 10 classes. What do you check first?

   **Expected:** The model is predicting uniformly. Try to overfit one batch. If that fails, check labels, learning rate, whether parameters are in the optimiser and whether gradients are non-zero.

2. *Apply:* Validation loss is lower than training loss from the start. Is that a bug?

   **Expected:** Often not. Dropout and augmentation make training harder, and training loss is averaged during the epoch while validation is measured after it. Check also for an easier or leaking validation set.

## 4. PyTorch fundamentals

### Tensors

1. *Explain:* What is the difference between `view` and `reshape`?

   **Expected:** view requires compatible contiguous memory and never copies. reshape returns a view when possible and otherwise copies.

2. *Do:* Convert a batch of images from (N, H, W, C) to (N, C, H, W).

   **Expected:** `x.permute(0, 3, 1, 2)`. Using reshape would keep the shape right but scramble the pixels.

### Autograd and nn.Module

1. *Explain:* Why must you call `optimizer.zero_grad()` in each step?

   **Expected:** `backward()` adds to existing gradients. Without clearing them, each step uses the sum of all previous gradients.

2. *Do:* Store layers in a plain Python list inside a module and print `len(list(model.parameters()))`.

   **Expected:** Those layers are missing because only attributes that are modules are registered. Use `nn.ModuleList`.

### Datasets, loops and checkpoints

1. *Explain:* Why should you avoid loading a pickled checkpoint from an unknown source?

   **Expected:** Unpickling can run arbitrary code. Load weights only, or use the safetensors format, which stores raw tensors without executable content.

2. *Do:* Write a training loop from memory with the five steps in the right order.

   **Expected:** Zero gradients, forward pass, loss, backward pass, optimiser step. The scheduler steps after the optimiser.

## 5. Hardware and efficiency

### GPU computing

1. *Explain:* nvidia-smi shows 95% memory used and 20% utilisation. What does it suggest?

   **Expected:** The model fits, but the GPU is often waiting, commonly for data loading or preprocessing. Profile the input pipeline.

2. *Do:* Estimate memory to hold the weights of a 7-billion-parameter model in float32, float16 and 4-bit.

   **Expected:** 28 GB, 14 GB and about 3.5 GB, before overheads, activations and caches.

### Faster and larger training

1. *Explain:* What does mixed precision change, and what is the benefit?

   **Expected:** Most operations run in 16-bit while sensitive ones stay in 32-bit. It reduces memory and speeds up training on supported hardware with little or no quality loss.

2. *Do:* Time an epoch with 0, 2 and 4 data-loading workers and explain the result.

   **Expected:** Time falls until loading is no longer the bottleneck, then stays flat or worsens.

## 6. Architectures and transfer

### Convolutional networks

1. *Explain:* Why do convolutions need far fewer parameters than a fully connected layer on images?

   **Expected:** The same small kernel is applied at every position, so weights are shared and each output looks only at a local region.

2. *Do:* Compute the output size for a 32×32 input with a 3×3 kernel, stride 2 and padding 1.

   **Expected:** floor((32 + 2 − 3) / 2) + 1 = 16, so 16×16.

### Transfer learning

1. *Explain:* You have 800 labelled images. Why start from a pretrained model?

   **Expected:** It already encodes general visual features, so only a small part must be learned from your data. Training from scratch would overfit.

2. *Do:* Freeze a pretrained backbone, replace the head for 5 classes and confirm which parameters train.

   **Expected:** Only the new head's parameters have `requires_grad=True`.

### TensorFlow and Keras awareness

1. *Explain:* How does `model.fit` in Keras compare to a PyTorch loop?

   **Expected:** fit hides the loop and offers callbacks. PyTorch usually shows the loop explicitly, which costs more code and gives more control.

2. *Do:* Write the same two-layer classifier in Keras and PyTorch and compare parameter counts.

   **Expected:** The counts match, which confirms that the architectures are equal.
