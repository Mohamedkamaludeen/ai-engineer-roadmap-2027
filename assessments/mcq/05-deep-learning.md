# Multiple choice — Module 05: Deep Learning

18 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/05-deep-learning.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · Neural network fundamentals*

How many trainable parameters does nn.Linear(100, 50) have?

- **A.** 150
- **B.** 5,000
- **C.** 5,050
- **D.** 5,100

## Question 2

*Beginner · Neural network fundamentals*

Why does a neural network need non-linear activation functions?

- **A.** They are needed only for image data
- **B.** They normalise the outputs of each layer, so that the gradients always have the same size
- **C.** Without them, any stack of layers equals a single linear layer
- **D.** They keep all weights positive

## Question 3

*Intermediate · Neural network fundamentals*

In PyTorch, a classifier ends with a softmax layer and is trained with nn.CrossEntropyLoss. What is the problem?

- **A.** CrossEntropyLoss only supports two classes
- **B.** There is no problem, because the loss function expects probabilities that sum to one
- **C.** Softmax outputs are not differentiable
- **D.** The loss applies log-softmax itself, so softmax is applied twice

## Question 4

*Intermediate · Neural network fundamentals*

A fresh 100-class classifier starts with a loss of 47. What does this suggest?

- **A.** The batch is too small
- **B.** Everything is normal for 100 classes
- **C.** Initial logits are far too large, often from bad initialisation or unnormalised inputs
- **D.** The learning rate is too low, so the model has not yet moved away from its starting point

## Question 5

*Beginner · Learning: backpropagation and optimisation*

What does backpropagation compute?

- **A.** The predictions for the next batch
- **B.** The new values of all weights after one step of the optimiser
- **C.** The optimal learning rate
- **D.** The gradient of the loss with respect to every parameter

## Question 6

*Intermediate · Learning: backpropagation and optimisation*

Training runs out of GPU memory at batch size 64. Which change keeps the same effective batch size?

- **A.** Use batch size 16 and quadruple the learning rate to compensate for it
- **B.** Use batch size 64 with more epochs
- **C.** Use batch size 16 and accumulate gradients over 4 steps
- **D.** Move the optimiser state to a second file

## Question 7

*Advanced · Learning: backpropagation and optimisation*

Gradient norms are normal near the output but about 1e-9 in the first layers of a deep network. Which remedy addresses the cause?

- **A.** A larger batch size
- **B.** A higher dropout rate
- **C.** Residual connections with normalisation and suitable initialisation
- **D.** Gradient clipping with a maximum norm, applied to every layer before the optimiser step

## Question 8

*Beginner · Making training work*

A model gives different predictions for the same input each time it is called in production. What was most likely forgotten?

- **A.** A larger test set
- **B.** model.eval()
- **C.** Shuffling the DataLoader
- **D.** optimizer.zero_grad()

## Question 9

*Intermediate · Making training work*

What is the recommended first test of a new training pipeline?

- **A.** Check that the model can overfit one small batch to near-zero loss
- **B.** Evaluate on the test set
- **C.** Train for 100 epochs on the full dataset
- **D.** Run a short hyperparameter search to find a learning rate that clearly reduces the loss

## Question 10

*Advanced · Making training work*

Why is layer normalisation preferred to batch normalisation in transformers?

- **A.** It normalises within each example, so it does not depend on batch size or other sequences
- **B.** It removes the need for residual connections, which makes very deep transformer stacks cheaper to train
- **C.** It is the only normalisation that runs on a GPU
- **D.** It has no learnable parameters

## Question 11

*Intermediate · PyTorch fundamentals*

What does this print?
```py
import torch
w = torch.tensor(2.0, requires_grad=True)
for _ in range(2):
    (w ** 2).backward()
print(w.grad)
```

- **A.** tensor(2.)
- **B.** An error, because backward was called twice
- **C.** tensor(8.)
- **D.** tensor(4.)

## Question 12

*Intermediate · PyTorch fundamentals*

Images have shape (8, 224, 224, 3), and the model expects (8, 3, 224, 224). Which operation is correct?

- **A.** x.reshape(8, 3, 224, 224)
- **B.** x.T
- **C.** x.permute(0, 3, 1, 2)
- **D.** x.view(8, 3, 224, 224)

## Question 13

*Advanced · PyTorch fundamentals*

Training loss is perfect, but a saved and reloaded model gives poor results. The code saved only model.state_dict() and the class builds layers in a Python list. What happened?

- **A.** The layers in the list were never registered, so reloading gave them new random weights
- **B.** The optimiser state was not saved with the weights, and the model needs it to reproduce its predictions
- **C.** state_dict does not store weights
- **D.** The model must be saved on the GPU

## Question 14

*Intermediate · Hardware and efficiency*

GPU utilisation drops to zero several times per second during training. Which change is most likely to help?

- **A.** More DataLoader workers and pinned memory
- **B.** Saving checkpoints less often and logging fewer metrics per epoch
- **C.** A lower learning rate
- **D.** A deeper model

## Question 15

*Beginner · Hardware and efficiency*

Roughly how much memory do the weights of a 3-billion-parameter model need in 16-bit precision?

- **A.** 12 GB
- **B.** 3 GB
- **C.** 6 GB
- **D.** 48 GB

## Question 16

*Intermediate · Architectures and transfer*

You have 600 photos in 4 classes. Which plan is the most sensible first step?

- **A.** Wait until you have a million images
- **B.** Train a vision transformer from scratch with strong data augmentation to multiply the number of examples
- **C.** Use a pretrained backbone, train a new head, then consider unfreezing the top layers
- **D.** Train a fully connected network on raw pixels

## Question 17

*Advanced · Architectures and transfer*

When fine-tuning a pretrained network, why use a smaller learning rate for the backbone than for the new head?

- **A.** Optimisers such as AdamW need a separate rate for each group of layers to calculate their averages
- **B.** The backbone has fewer parameters
- **C.** It makes inference faster
- **D.** The backbone already holds useful features that large steps would destroy

## Question 18

*Beginner · Architectures and transfer*

What mainly distinguishes Keras from plain PyTorch?

- **A.** Keras can only run on CPUs
- **B.** Keras offers a high-level compile/fit interface, while PyTorch usually exposes the training loop
- **C.** PyTorch cannot be deployed to production
- **D.** Keras models have no weights
