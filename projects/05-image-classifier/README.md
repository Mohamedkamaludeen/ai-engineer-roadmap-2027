# Project 05 — Neural Network Image Classifier

| | |
|---|---|
| Skill level | Intermediate |
| Skills covered | PyTorch, convolutional networks, training loops, augmentation, distribution shift, error analysis |
| Prerequisites | Module 05 |
| Type | Small project |

## Real-world problem
A toy factory sorts parts with five shapes on a conveyor belt. A classifier works well in the laboratory. In the second plant, with another camera, parts arrive rotated, darker and with more noise, and the laboratory model fails. Build a classifier that works in both places and show that it does.

## Requirements
### Functional requirements
1. Create the data with `python data/make_data.py` (2,500 training images, 600 test images, 600 images from the second plant; grey, 24 × 24 pixels).
2. Write your own PyTorch training loop with validation, checkpoints and a fixed seed.
3. Train a fully connected network as baseline and a small convolutional network.
4. Measure both on your validation data, and save predictions for `test.npz` and `field.npz`.
5. Improve the result on the field images without using them for training, for example with augmentation.
6. Show a confusion matrix and the 12 worst errors as images, and describe the pattern.
7. Offer `predict.py <image.png>`, which prints class and probability.

### Non-functional requirements
- Training takes under five minutes on a normal CPU.
- Running the training twice with the same seed gives nearly the same result (difference below 1.5 points).

## Suggested architecture
```mermaid
flowchart LR
  I["image 1 x 24 x 24"] --> A[augmentation, only in training]
  A --> C1[conv 16 + ReLU + pool]
  C1 --> C2[conv 32 + ReLU + pool]
  C2 --> C3[conv 64 + ReLU + pool]
  C3 --> H[linear + dropout]
  H --> L[5 logits]
```

## Suggested technology stack
Python, NumPy, PyTorch, Matplotlib, pytest.

## Folder structure
```text
shape-classifier/
├── data/                 # created by make_data.py
├── src/{data,model,train,evaluate,predict}.py
├── runs/                 # checkpoints and metrics
├── reports/report.md
└── tests/
```

## Implementation steps
1. Look at 50 images with their labels and at 50 field images. Write down the differences.
2. Split off 15% of the training images for validation.
3. Check the initial loss (about ln 5 = 1.61), then overfit 20 images.
4. Train the baseline and the convolutional network, and plot the curves.
5. Predict the field images and write down the drop in accuracy honestly. Do not adjust anything by looking at the field labels.
6. Add rotation, contrast and noise to the training. Explain why these transformations imitate the new camera.
7. Analyse the remaining errors by class pair.
8. Write `predictions_test.csv` and `predictions_field.csv` with the columns `index, label`.

## Input examples
`train.npz` contains `images` with shape (2500, 24, 24), type uint8, and `labels` with 0 to 4 for circle, square, triangle, cross and ring.

## Expected outputs
A measured reference run (small network with three convolution layers, CPU):

| Model | Test | Field |
|---|---|---|
| Without augmentation | 98.7% | 58.0% |
| With rotation, contrast and noise | 96.0% | 76.5% |
| **Limits to pass** | **94%** | **72%** |

Your numbers will differ by a few points. The large gap in the first row is the main lesson.

## Test cases
| Test | Expected |
|---|---|
| Model output for a batch of 7 images | Shape (7, 5) |
| Model in eval mode, same input twice | Identical output |
| Training on 20 images | More than 95% accuracy on these images |
| Augmentation with strength 0 | Image unchanged |

## Edge cases
- Image with the wrong size or with three colour channels in `predict.py`
- Low contrast images in which the shape is hardly visible
- Circles that look like squares because of noise

## Validation
```text
python validation/check.py predictions_test.csv predictions_field.csv
```

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Training correctness | 30 | 3 | Own loop, sanity checks, curves, reproducible |
| Results in both places | 30 | 2 | Both limits passed without using the field labels |
| Error analysis | 25 | 2 | Pattern explained with images and numbers |
| Code and documentation | 15 | 2 | Tests, predict script, clear report |

## Stretch goals
- Compare with a pretrained network whose images are enlarged
- Export to ONNX and compare speed and predictions
- Add the answer "unsure" and draw accuracy against the share of answered images

## Interview discussion points
- Why did 98.7% in the laboratory say so little about the second plant?
- Which augmentation helped most, and how did you find out?
- Why did the accuracy on the normal test fall slightly with augmentation? Is this acceptable?
- How would you notice such a problem in production without labels?

## Completion checklist
- [ ] Initial loss and overfitting test documented
- [ ] Baseline and convolutional network compared
- [ ] Both limits reached in the validation script
- [ ] Confusion matrix and 12 worst errors discussed
- [ ] `predict.py` works for a single image and gives clear errors
