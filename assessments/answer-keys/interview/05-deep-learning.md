# Interview answers — Module 05: Deep Learning

## 1. Explain backpropagation to a backend engineer.

**Short answer (what must be in the first 30 seconds):** It works out how much each weight contributed to the error by applying the chain rule from the output back to the input.

**Detailed answer:** The forward pass builds a graph of operations and stores intermediate values. Each operation knows how its output changes with its inputs. Starting from the loss, we multiply these local effects backward, and every parameter receives its gradient in one pass. The optimiser then moves each weight a small step against its gradient.

**Be ready for:** Why are activations stored? What is the cost relative to the forward pass? What can go wrong in very deep networks?

## 2. Your loss is not decreasing. What is your debugging order?

**Short answer (what must be in the first 30 seconds):** Check data and labels, check the initial loss, overfit one batch, then examine learning rate, gradients and the loop itself.

**Detailed answer:** Plot several inputs after preprocessing with their labels. Compare the initial loss with theory. Try to overfit ten examples; if this fails, the bug is in the model, loss or loop. Check that parameters are registered with the optimiser, gradients are non-zero, zero_grad is called and the learning rate is sensible. Only after these checks consider the architecture.

**Be ready for:** What does loss = ln(C) tell you? How do you spot label misalignment? What do NaNs usually mean?

## 3. Compare SGD with momentum and AdamW.

**Short answer (what must be in the first 30 seconds):** AdamW adapts the step per parameter and works well with little tuning; SGD with momentum can generalise well on vision tasks but is more sensitive to the learning rate.

**Detailed answer:** AdamW keeps running averages of gradients and squared gradients, so memory for optimiser state is about twice the parameters. Its decoupled weight decay is the standard for transformers. SGD stores one momentum buffer. I start with AdamW and consider SGD for large convolutional networks with a tuned schedule.

**Be ready for:** Why is weight decay decoupled? Why use warm-up? How does optimiser state affect checkpoint size?

## 4. How does dropout work, and how does it interact with inference?

**Short answer (what must be in the first 30 seconds):** It randomly zeroes activations in training to prevent co-adaptation, and it is switched off in inference.

**Detailed answer:** Inverted dropout scales the kept activations by 1/(1−p) in training so that the expected value matches inference, where nothing is dropped. Forgetting eval mode gives noisy predictions. Large modern language models often use little or no dropout in pretraining because data volume already regularises; it is more useful when fine-tuning on small sets.

**Be ready for:** What other layers behave differently in eval mode? How would you use dropout for uncertainty estimates? Where would you place it?

## 5. Write the skeleton of a PyTorch training loop and explain each line.

**Short answer (what must be in the first 30 seconds):** For each batch: zero gradients, forward, loss, backward, clip if needed, step, scheduler; then evaluate in eval mode without gradients and save the best checkpoint.

**Detailed answer:** Move data to the device, call the module rather than forward so hooks run, pass logits to the loss, and aggregate metrics weighted by batch size. Validation runs under inference mode with eval behaviour and then training mode is restored. Save model, optimiser, scheduler, step, configuration and random state so that a run can be resumed exactly.

**Be ready for:** Where does mixed precision go? How do you handle the last smaller batch? When would you use a trainer library?

## 6. GPU utilisation is low. How do you find the bottleneck?

**Short answer (what must be in the first 30 seconds):** Time the data loading, host-to-device transfer and compute separately, then fix the slowest.

**Detailed answer:** If replacing real data with a constant tensor raises utilisation, the input pipeline is the limit: add workers, pin memory, cache decoded data or move augmentation to the GPU. If not, look for small batches, frequent synchronisation such as .item() or printing in each step, or CPU-side Python overhead. A profiler trace confirms the gaps.

**Be ready for:** What does pinned memory do? Why does .item() slow training? How does batch size affect utilisation?

## 7. When do you use feature extraction and when full fine-tuning?

**Short answer (what must be in the first 30 seconds):** Feature extraction for little data similar to the source; fine-tuning when there is more data or a bigger domain difference.

**Detailed answer:** Freezing the backbone is cheap, stable and hard to overfit. Unfreezing upper layers with a low learning rate adapts higher-level features. With very different domains, even early layers may need to change. Always compare against the frozen baseline because the extra cost is not always repaid.

**Be ready for:** What preprocessing must match? What is catastrophic forgetting? How do licences affect your choice?

## 8. Explain vanishing and exploding gradients and the modern remedies.

**Short answer (what must be in the first 30 seconds):** Repeated multiplication of factors below or above one shrinks or blows up gradients. Residual connections, normalisation, careful initialisation, suitable activations and clipping address them.

**Detailed answer:** With L layers the gradient is a product of L Jacobians. Residual connections add an identity path, so the product does not collapse. Normalisation keeps activations in a range where derivatives are healthy. Clipping caps rare explosions, which matters for recurrent networks and unstable early transformer training. Monitoring the gradient norm per layer turns the problem into something observable.

**Be ready for:** Why did LSTMs help? What does the gradient norm look like before a NaN? Does clipping bias the update?

## 9. Estimate the memory needed to train a 1-billion-parameter model with AdamW in mixed precision.

**Short answer (what must be in the first 30 seconds):** Roughly 4 GB of float32 weights, 4 GB of gradients and 8 GB of optimiser state, plus activations, so about 16 GB before activations.

**Detailed answer:** The estimate depends on whether master weights are kept in float32 and on the optimiser. Activations scale with batch size, sequence length and depth and often dominate. Gradient checkpointing trades compute for activation memory, accumulation reduces the batch per step, and LoRA removes most gradient and optimiser memory by training few parameters.

**Be ready for:** What changes for inference only? How does sharded training distribute this? How would you verify the estimate?

## 10. How do you explain the relationship between PyTorch, TensorFlow, Keras and JAX?

**Short answer (what must be in the first 30 seconds):** They are tensor libraries with automatic differentiation. PyTorch dominates research and LLM tooling, TensorFlow remains in many production systems, Keras is a high-level API over several backends, and JAX favours functional transformations.

**Detailed answer:** Skills transfer because tensors, layers, losses, optimisers and autograd exist in all of them. The choice usually follows the team, the available pretrained models and deployment targets. ONNX allows some models to move between ecosystems.

**Be ready for:** When would you choose Keras? What does ONNX convert and what does it not? How do you assess a framework's risk?
