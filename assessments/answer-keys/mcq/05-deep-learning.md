# Answer key — Module 05: Deep Learning

## Question 1: C

*How many trainable parameters does nn.Linear(100, 50) have?*

One bias belongs to each output neuron. Parameter counting is also how you estimate memory.

- **A** is wrong. It adds the sizes instead of multiplying them.
- **B** is wrong. This forgets the bias of each output unit.
- **C** is correct. 100 × 50 weights plus 50 biases.
- **D** is wrong. It counts one bias per input rather than per output.

## Question 2: C

*Why does a neural network need non-linear activation functions?*

Depth becomes useful only when something non-linear sits between the linear maps.

- **A** is wrong. The argument holds for every input type.
- **B** is wrong. Activations do not normalise; that is the job of normalisation layers.
- **C** is correct. The product of matrices is one matrix.
- **D** is wrong. Activations act on outputs, not on weights.

## Question 3: D

*In PyTorch, a classifier ends with a softmax layer and is trained with nn.CrossEntropyLoss. What is the problem?*

Return logits from the model and apply softmax only when you need probabilities for display or decisions.

- **A** is wrong. It supports any number of classes.
- **B** is wrong. The loss expects raw logits.
- **C** is wrong. They are.
- **D** is correct. Gradients become small and training is slow.

## Question 4: C

*A fresh 100-class classifier starts with a loss of 47. What does this suggest?*

Checking the first loss value against theory costs a minute and catches many bugs.

- **A** is wrong. Batch size adds noise but not a tenfold increase.
- **B** is wrong. The expected value is about 4.6.
- **C** is correct. A uniform prediction would give ln(100) ≈ 4.6.
- **D** is wrong. The learning rate has not been used at the first step.

## Question 5: D

*What does backpropagation compute?*

Keep the two roles apart: backward() fills gradients, and optimizer.step() changes weights.

- **A** is wrong. This is the forward pass.
- **B** is wrong. The optimiser does this using the gradients.
- **C** is wrong. The learning rate is chosen by you or a schedule.
- **D** is correct. It applies the chain rule backward through the graph.

## Question 6: C

*Training runs out of GPU memory at batch size 64. Which change keeps the same effective batch size?*

Divide the loss by the number of accumulation steps. Layers such as batch norm still see the small batch.

- **A** is wrong. This changes the optimisation and not the effective batch.
- **B** is wrong. Memory per step is unchanged.
- **C** is correct. The sum of four small backward passes approximates one large batch.
- **D** is wrong. Activations, not files, are usually the problem.

## Question 7: C

*Gradient norms are normal near the output but about 1e-9 in the first layers of a deep network. Which remedy addresses the cause?*

This is the vanishing gradient problem. It motivated ReLU, residual networks and, for sequences, gating and attention.

- **A** is wrong. It reduces noise but does not fix vanishing.
- **B** is wrong. Dropout regularises and does not restore gradient flow.
- **C** is correct. They give gradients a short path and keep activations in a healthy range.
- **D** is wrong. Clipping limits large gradients, which is the opposite problem.

## Question 8: B

*A model gives different predictions for the same input each time it is called in production. What was most likely forgotten?*

Use eval() to change layer behaviour and no_grad() or inference_mode() to save memory. They are independent.

- **A** is wrong. This cannot change a single prediction.
- **B** is correct. Dropout stays active in training mode and randomises outputs.
- **C** is wrong. Order does not affect a single input in eval mode.
- **D** is wrong. No gradients are used at inference.

## Question 9: A

*What is the recommended first test of a new training pipeline?*

A network with enough capacity must be able to memorise ten examples. It is the "hello world" of training.

- **A** is correct. If it cannot, there is a bug in data, model or loop.
- **B** is wrong. The test set must not guide debugging.
- **C** is wrong. This hides bugs behind a long wait.
- **D** is wrong. Tuning a broken pipeline wastes compute.

## Question 10: A

*Why is layer normalisation preferred to batch normalisation in transformers?*

Batch norm's behaviour depends on batch composition, which is awkward for padding, small batches and autoregressive inference.

- **A** is correct. This suits variable lengths and one-token-at-a-time generation.
- **B** is wrong. Both are used together.
- **C** is wrong. Both run on GPUs.
- **D** is wrong. It commonly has a scale and sometimes a bias.

## Question 11: C

*What does this print?*

Accumulation is deliberate and useful, but in a normal loop you must call zero_grad().

- **A** is wrong. This is the value of w.
- **B** is wrong. Each iteration builds a new graph, so it is allowed.
- **C** is correct. Each backward adds 2w = 4 to the gradient, giving 8.
- **D** is wrong. This would need the gradient to be cleared between calls.

## Question 12: C

*Images have shape (8, 224, 224, 3), and the model expects (8, 3, 224, 224). Which operation is correct?*

This bug trains without errors at mediocre accuracy. Plot a transformed image to catch it.

- **A** is wrong. The shape is right, but values are reassigned to wrong positions.
- **B** is wrong. It reverses dimensions and gives the wrong order.
- **C** is correct. It reorders the axes and keeps each pixel's channels together.
- **D** is wrong. Same scrambling as reshape.

## Question 13: A

*Training loss is perfect, but a saved and reloaded model gives poor results. The code saved only model.state_dict() and the class builds layers in a Python list. What happened?*

The registered layers had learned to work around one fixed random initialisation, which the checkpoint never stored. Compare the parameter count with your hand calculation whenever you write a module.

- **A** is correct. Only Module attributes and ModuleList entries are registered, saved and optimised.
- **B** is wrong. It affects resuming training, not inference.
- **C** is wrong. It stores all registered parameters and buffers.
- **D** is wrong. Device does not affect registration.

## Question 14: A

*GPU utilisation drops to zero several times per second during training. Which change is most likely to help?*

Measure the time waiting for data separately from the time in the forward and backward passes.

- **A** is correct. The GPU waits for batches prepared on the CPU.
- **B** is wrong. Those pauses occur rarely, not several times per second.
- **C** is wrong. Optimisation settings do not affect utilisation.
- **D** is wrong. It increases GPU work without fixing the stalls.

## Question 15: C

*Roughly how much memory do the weights of a 3-billion-parameter model need in 16-bit precision?*

Weights are only the start. Inference adds the KV cache and training adds gradients, optimiser state and activations.

- **A** is wrong. This is the 32-bit size.
- **B** is wrong. This is the 8-bit size.
- **C** is correct. 3 billion × 2 bytes.
- **D** is wrong. This treats 16 bits as 16 bytes.

## Question 16: C

*You have 600 photos in 4 classes. Which plan is the most sensible first step?*

Use the same normalisation and input size that the pretrained model expects, or accuracy will drop for no visible reason.

- **A** is wrong. Transfer learning works well with hundreds.
- **B** is wrong. Augmentation does not replace the data volume needed to learn general features.
- **C** is correct. It reuses general features and limits overfitting.
- **D** is wrong. It ignores spatial structure and overfits.

## Question 17: D

*When fine-tuning a pretrained network, why use a smaller learning rate for the backbone than for the new head?*

A common sequence is to train only the head first, then unfreeze with a 10 to 100 times smaller rate.

- **A** is wrong. It is a choice, not a requirement.
- **B** is wrong. It usually has many more.
- **C** is wrong. Learning rate has no effect on inference speed.
- **D** is correct. The head starts random and needs larger updates.

## Question 18: B

*What mainly distinguishes Keras from plain PyTorch?*

Learn one deeply and read the other. Concepts map almost one to one.

- **A** is wrong. It supports GPUs and TPUs.
- **B** is correct. Both can do the other with extra code.
- **C** is wrong. It is widely deployed.
- **D** is wrong. They have the same kind of parameters.
