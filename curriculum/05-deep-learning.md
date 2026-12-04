# Module 05 — Deep Learning

Understand neural networks from a single neuron to a full PyTorch training loop, then train, debug, regularise, checkpoint and reuse models on CPU and GPU.

**Stage:** Deep Learning Engineer · **Milestone:** You can build a network by hand, rebuild it in PyTorch, and diagnose a training run from its curves.

## Learning objectives

- Explain forward propagation and backpropagation with shapes and numbers
- Write a correct PyTorch training and evaluation loop without copying one
- Choose activations, losses, optimisers, batch sizes and learning-rate schedules for a reason
- Diagnose failed training systematically, starting with overfitting a single batch
- Use GPUs efficiently and explain where time and memory go
- Apply transfer learning and compare PyTorch with Keras at a practical level

## Prerequisites

- Module 02: matrix multiplication, gradients, chain rule, softmax and cross-entropy
- Module 04: train, validation and test splits, overfitting and regularisation

## What changes for a software engineer

**You can reuse:**

- A model is a composable component tree, like a React tree with a forward pass instead of render
- Checkpointing and resuming are the same problem as fault-tolerant batch jobs
- Profiling skills transfer: first find whether the CPU, the data path or the GPU is the bottleneck

**You need to extend:**

- Bugs rarely raise exceptions; they show up as a loss that is merely worse than it should be
- Performance depends on memory bandwidth and transfer, not only on operations per second
- Reproducibility is approximate, because some GPU kernels are non-deterministic

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Neural network fundamentals

*A network is repeated linear maps with non-linearities in between. Everything else is scale and engineering.*

#### Neurons and layers `Core`

- [ ] Neural network fundamentals
- [ ] Neurons
- [ ] Layers
- [ ] Weights
- [ ] Biases
- [ ] Input, hidden and output layers
- [ ] Fully connected (linear) layers
- [ ] Counting parameters
- [ ] Depth vs width
- [ ] Why a non-linearity is required
- [ ] Universal approximation (awareness) `Advanced`

**Validate yourself:**

1. *Explain:* What happens if you stack ten linear layers without activation functions?
2. *Do:* Count parameters for a network 784 → 128 → 10 with biases.

#### Activation functions `Core`

- [ ] Activation functions
- [ ] Sigmoid and saturation
- [ ] Tanh
- [ ] ReLU
- [ ] Dead ReLU units
- [ ] Leaky ReLU
- [ ] GELU and SiLU in transformers
- [ ] Gated units (SwiGLU) `Important`
- [ ] Softmax as an output function
- [ ] Matching output activation to the task

**Validate yourself:**

1. *Explain:* Why did ReLU replace sigmoid in hidden layers?
2. *Do:* Name the output activation and loss for regression, binary classification, single-label and multi-label classification.

#### Forward propagation and loss functions `Core`

- [ ] Forward propagation
- [ ] Computation graph
- [ ] Logits vs probabilities
- [ ] Loss functions
- [ ] Mean squared error
- [ ] Cross-entropy loss
- [ ] Binary cross-entropy with logits
- [ ] Class weights
- [ ] Label smoothing `Important`
- [ ] Reduction over a batch
- [ ] Expected initial loss as a sanity check

**Validate yourself:**

1. *Explain:* What should the initial cross-entropy loss be for a 10-class problem with a fresh network?
2. *Do:* Compute a forward pass by hand for input [1, 2], weights [0.5, −1], bias 1 and ReLU.

### 2. Learning: backpropagation and optimisation

*This is the engine. Understand it once by hand and then trust autograd.*

#### Backpropagation `Core`

- [ ] Backpropagation
- [ ] Chain rule through a graph
- [ ] Local gradients
- [ ] Gradient accumulation at shared nodes
- [ ] Vanishing gradients
- [ ] Exploding gradients
- [ ] Gradient clipping
- [ ] Skip connections as a remedy
- [ ] Gradient checking
- [ ] Memory cost of storing activations

**Validate yourself:**

1. *Explain:* Why does training need much more memory than inference for the same model?
2. *Do:* Derive the gradient of softmax followed by cross-entropy with respect to the logits.

#### Optimizers and schedules `Core`

- [ ] Gradient descent in deep learning
- [ ] Optimizers
- [ ] SGD with momentum
- [ ] Adam
- [ ] AdamW and decoupled weight decay
- [ ] Learning rate
- [ ] Learning rate finder sweep
- [ ] Warm-up
- [ ] Cosine and step decay
- [ ] Batch size
- [ ] Relationship between batch size and learning rate
- [ ] Epochs
- [ ] Steps vs epochs
- [ ] Gradient accumulation to simulate larger batches

**Validate yourself:**

1. *Explain:* How does AdamW differ from Adam with L2 regularisation?
2. *Do:* 50,000 images, batch size 128, 10 epochs: how many optimiser steps?

### 3. Making training work

*These techniques decide whether a network trains at all, and whether it generalises.*

#### Initialisation and normalisation `Core`

- [ ] Weight initialization
- [ ] Breaking symmetry
- [ ] Xavier and He initialisation
- [ ] Batch normalization
- [ ] Training vs inference behaviour of batch norm
- [ ] Layer normalisation
- [ ] RMSNorm `Important`
- [ ] Pre-norm vs post-norm `Advanced`
- [ ] Input normalisation

**Validate yourself:**

1. *Explain:* Why can't all weights start at zero?
2. *Do:* Run a model containing dropout and batch norm in train mode and in eval mode on one sample.

#### Regularisation and generalisation `Core`

- [ ] Dropout
- [ ] Weight decay
- [ ] Data augmentation
- [ ] Early stopping
- [ ] Label noise
- [ ] Mixup (awareness) `Optional`
- [ ] Model capacity vs dataset size
- [ ] Validation curves
- [ ] Ensembling `Optional`

**Validate yourself:**

1. *Explain:* What does dropout do, and what must change at inference?
2. *Do:* Train with and without augmentation on a small image set and compare the train-validation gap.

#### Debugging training runs `Core`

- [ ] Overfitting a single batch first
- [ ] Checking the initial loss
- [ ] Inspecting inputs after preprocessing
- [ ] Reading loss curves
- [ ] Detecting NaN and infinity
- [ ] Monitoring gradient norms
- [ ] Shape and broadcasting bugs
- [ ] Forgetting zero_grad
- [ ] Forgetting eval mode
- [ ] Wrong label alignment
- [ ] Changing one thing at a time

**Validate yourself:**

1. *Explain:* The loss will not drop below 2.30 on 10 classes. What do you check first?
2. *Apply:* Validation loss is lower than training loss from the start. Is that a bug?

### 4. PyTorch fundamentals

*PyTorch is the working language of modern AI. Write the loop yourself before using any trainer abstraction.*

#### Tensors `Core`

- [ ] PyTorch fundamentals
- [ ] Tensors
- [ ] Creating tensors and dtypes
- [ ] Tensor operations
- [ ] Reshape, view and permute
- [ ] Contiguity
- [ ] Broadcasting
- [ ] Indexing and masking
- [ ] Moving between NumPy and PyTorch
- [ ] Device placement
- [ ] In-place operations and their risk
- [ ] `torch.no_grad` and `inference_mode`

**Validate yourself:**

1. *Explain:* What is the difference between `view` and `reshape`?
2. *Do:* Convert a batch of images from (N, H, W, C) to (N, C, H, W).

#### Autograd and nn.Module `Core`

- [ ] Autograd
- [ ] `requires_grad` and leaf tensors
- [ ] `backward()` and `.grad`
- [ ] Gradient accumulation by default
- [ ] `detach()`
- [ ] nn.Module
- [ ] Parameters and buffers
- [ ] `forward` and why you call the module
- [ ] nn.Sequential
- [ ] Registering submodules and ModuleList
- [ ] `state_dict`
- [ ] Hooks `Advanced`
- [ ] Custom autograd functions `Optional`

**Validate yourself:**

1. *Explain:* Why must you call `optimizer.zero_grad()` in each step?
2. *Do:* Store layers in a plain Python list inside a module and print `len(list(model.parameters()))`.

#### Datasets, loops and checkpoints `Core`

- [ ] Datasets and DataLoaders
- [ ] `__len__` and `__getitem__`
- [ ] Batching and collate functions
- [ ] Shuffling
- [ ] Worker processes and pinned memory
- [ ] Training loops
- [ ] Optimizers step order
- [ ] Training and inference modes
- [ ] Evaluation loop
- [ ] Saving and loading models
- [ ] Model checkpoints
- [ ] Resuming with optimiser and scheduler state
- [ ] Seeding and determinism
- [ ] Safe loading of weights from untrusted files
- [ ] Experiment logging

**Validate yourself:**

1. *Explain:* Why should you avoid loading a pickled checkpoint from an unknown source?
2. *Do:* Write a training loop from memory with the five steps in the right order.

### 5. Hardware and efficiency

*Compute is the main cost in AI. Engineers who know where it goes save real money.*

#### GPU computing `Core`

- [ ] GPU and CPU
- [ ] Why GPUs suit matrix work
- [ ] CUDA fundamentals
- [ ] Device memory vs system memory
- [ ] Moving data and transfer cost
- [ ] Out-of-memory errors and remedies
- [ ] Utilisation vs memory use
- [ ] CPU-bound data loading
- [ ] Alternatives: Apple MPS, AMD ROCm, TPUs `Important`
- [ ] Estimating model memory from parameters and dtype

**Validate yourself:**

1. *Explain:* nvidia-smi shows 95% memory used and 20% utilisation. What does it suggest?
2. *Do:* Estimate memory to hold the weights of a 7-billion-parameter model in float32, float16 and 4-bit.

#### Faster and larger training `Important`

- [ ] Mixed precision with bfloat16 or float16
- [ ] Loss scaling `Advanced`
- [ ] `torch.compile`
- [ ] Gradient checkpointing `Advanced`
- [ ] Data parallel vs model parallel
- [ ] Distributed data parallel basics `Advanced`
- [ ] Profiling a training step
- [ ] Cost per experiment
- [ ] Choosing a smaller model first

**Validate yourself:**

1. *Explain:* What does mixed precision change, and what is the benefit?
2. *Do:* Time an epoch with 0, 2 and 4 data-loading workers and explain the result.

### 6. Architectures and transfer

*You will rarely design an architecture, but you must choose, adapt and reason about them.*

#### Convolutional networks `Important`

- [ ] Convolution and locality
- [ ] Kernels, stride and padding
- [ ] Feature maps and channels
- [ ] Pooling
- [ ] Weight sharing
- [ ] Residual networks
- [ ] Output shape calculation
- [ ] Vision transformers (awareness)
- [ ] When CNNs are still a good choice

**Validate yourself:**

1. *Explain:* Why do convolutions need far fewer parameters than a fully connected layer on images?
2. *Do:* Compute the output size for a 32×32 input with a 3×3 kernel, stride 2 and padding 1.

#### Transfer learning `Core`

- [ ] Transfer learning
- [ ] Pretrained backbones
- [ ] Feature extraction vs fine-tuning
- [ ] Freezing layers
- [ ] Replacing the head
- [ ] Discriminative learning rates `Important`
- [ ] Matching preprocessing to the pretrained model
- [ ] How much data is enough
- [ ] Licence of the pretrained weights

**Validate yourself:**

1. *Explain:* You have 800 labelled images. Why start from a pretrained model?
2. *Do:* Freeze a pretrained backbone, replace the head for 5 classes and confirm which parameters train.

#### TensorFlow and Keras awareness `Optional`

- [ ] TensorFlow and Keras positioning
- [ ] Keras Sequential and functional APIs
- [ ] compile, fit and evaluate
- [ ] Keras 3 multi-backend support
- [ ] Mapping Keras concepts to PyTorch
- [ ] JAX (awareness)
- [ ] Converting models with ONNX
- [ ] When a job requires TensorFlow

**Validate yourself:**

1. *Explain:* How does `model.fit` in Keras compare to a PyTorch loop?
2. *Do:* Write the same two-layer classifier in Keras and PyTorch and compare parameter counts.

## Practical exercises

- Train a two-layer network on XOR with hand-written gradients, then delete the gradient code and use autograd
- Overfit ten images to 100% accuracy before training on the full dataset
- Break a working training loop in five ways and record the symptom of each
- Build Project 05 (Neural Network Image Classifier)

## Assessments

- Multiple choice (18 questions): `assessments/mcq/05-deep-learning.md`
- Interview questions (10): `assessments/interview/05-deep-learning.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/05-deep-learning.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/05-deep-learning.md`

## Related projects

- Project 05 — Neural Network Image Classifier: `projects/05-image-classifier/README.md`

## Completion criteria

- [ ] All 153 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 30 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can build a network by hand, rebuild it in PyTorch, and diagnose a training run from its curves.
