# Answer key — Module 17: Advanced AI Engineering

## Question 1: D

*A PDF was exported from a word processor. What should you try before OCR?*

Detect pages without text automatically and use OCR only for them.

- **A** is wrong. It adds errors.
- **B** is wrong. It works but is slower, costs more and can invent text that the file already contains exactly.
- **C** is wrong. This would lower the quality.
- **D** is correct. Digital PDFs contain exact characters.

## Question 2: B

*The reference is "total 1,250.00" and OCR returns "total 1,260.00". Character error rate is low. Why can this still be a serious error?*

Evaluate per field and use arithmetic checks, such as lines that must add up to the total.

- **A** is wrong. They can.
- **B** is correct. Character metrics do not weigh importance.
- **C** is wrong. It is common with checks.
- **D** is wrong. It means the opposite.

## Question 3: D

*An extraction pipeline processes 85% of documents automatically with 98% field accuracy. After a change, it is 95% automatic. What else must you know?*

Compare automation rates at the same accuracy, or calculate total cost including errors.

- **A** is wrong. It is a detail at most.
- **B** is wrong. Quality may have fallen.
- **C** is wrong. Speed does not show whether more errors pass.
- **D** is correct. More automation may simply let more errors through.

## Question 4: A

*Which task is a typical weakness of general vision-language models?*

Use a detection model if counts or positions must be exact.

- **A** is correct. Accuracy drops with number and density.
- **B** is wrong. It is easy.
- **C** is wrong. It is a strength.
- **D** is wrong. It is easy.

## Question 5: D

*A vision-language model misreads a serial number in a 4K photo. What should you try first?*

A two-step approach works well: find the region first, then read it.

- **A** is wrong. It adds no pixels.
- **B** is wrong. It adds no pixels.
- **C** is wrong. The resolution stays the same.
- **D** is correct. The whole image is scaled down, so details disappear.

## Question 6: A

*12 shelf problems must be detected in 20,000 photos per day with positions and stable results. What is a reasonable production choice?*

General models are excellent for a quick start and for creating training data under review.

- **A** is correct. It is cheap, fast and gives boxes.
- **B** is wrong. Most problems are not text.
- **C** is wrong. It does not scale.
- **D** is wrong. Cost, stability and exact positions are questionable at this volume.

## Question 7: C

*What is the word error rate if the reference has 10 words and the output has 1 substitution, 1 deletion and 2 insertions?*

The rate can exceed 100% because insertions count. Look at errors in names and numbers separately.

- **A** is wrong. It would be the accuracy of something else.
- **B** is wrong. It ignores the insertions.
- **C** is correct. (1 + 1 + 2) / 10.
- **D** is wrong. It divides by the wrong length.

## Question 8: D

*A voice agent feels slow: 0.8 s silence detection, 0.5 s recognition, 1.9 s model until complete answer, 0.6 s speech synthesis. What is the best first improvement?*

Afterwards, tune the end-of-speech detection and choose a model with a fast first token.

- **A** is wrong. It adds another round.
- **B** is wrong. It may help accuracy but adds time to each turn.
- **C** is wrong. It makes the delay worse.
- **D** is correct. Speech can begin after the first sentence and not after the complete answer.

## Question 9: D

*Which condition is necessary before cloning a person's voice?*

Label synthetic speech, and restrict who can create it.

- **A** is wrong. It is a technical detail.
- **B** is wrong. Technical needs do not replace permission.
- **C** is wrong. Public availability is not consent.
- **D** is correct. Voices are personal, and misuse causes serious harm.

## Question 10: A

*A question can only be answered from a diagram, but the RAG index contains text only. Which approach makes it answerable?*

Check how many real questions depend on figures before building this.

- **A** is correct. Both search and answer need access to the content.
- **B** is wrong. The evidence is missing.
- **C** is wrong. The information in the figure itself is still missing.
- **D** is wrong. The words are still missing.

## Question 11: A

*Which question benefits most from a knowledge graph?*

Graphs cost extraction, entity resolution and maintenance. Prove the need with a list of real questions.

- **A** is correct. It needs several relations to be followed exactly.
- **B** is wrong. No relation is needed.
- **C** is wrong. It is not a retrieval task.
- **D** is wrong. A text search is sufficient.

## Question 12: B

*Graph extraction creates separate nodes for "IBM", "I.B.M." and "International Business Machines". Which step is missing?*

Without it, paths through the graph break and answers are incomplete without any error message.

- **A** is wrong. It removes repeated passages and does not merge names.
- **B** is correct. Different names for the same entity must be merged.
- **C** is wrong. It concerns the model size.
- **D** is wrong. It is unrelated.

## Question 13: D

*For which task is a small language model usually a good candidate?*

Test it on your cases. A tuned small model often equals a large one on narrow tasks.

- **A** is wrong. It needs broad knowledge and careful reasoning.
- **B** is wrong. It needs wide knowledge.
- **C** is wrong. It needs long reasoning.
- **D** is correct. The task is narrow and repeatable.

## Question 14: C

*What is a real advantage of on-device inference?*

Choose it for a specific benefit, and define what happens on weak devices.

- **A** is wrong. Inference uses energy.
- **B** is wrong. They are slower and fragmented.
- **C** is correct. Privacy and availability improve.
- **D** is wrong. Devices limit model size.

## Question 15: B

*Speculative decoding brings no speed-up on your workload. What is the most likely reason?*

Measure the acceptance rate for your language and domain, and try a better matching draft model.

- **A** is wrong. It is used for text.
- **B** is correct. Checking rejected drafts costs time without gain.
- **C** is wrong. Greedy decoding usually has higher acceptance.
- **D** is wrong. Then there would be little to gain, but the typical cause is a low acceptance rate.

## Question 16: D

*When should you send a request to a reasoning model?*

A router based on task type is usually simpler and more reliable than letting a model decide each time.

- **A** is wrong. They need no reasoning.
- **B** is wrong. Reasoning takes longer.
- **C** is wrong. Importance is not difficulty; simple tasks become slow and expensive.
- **D** is correct. The extra cost must pay for itself.

## Question 17: B

*A paper reports that a new architecture beats transformers on one benchmark. What is the best reaction for a product team?*

Keep a small list of adopt, observe and ignore, with dates and your own evaluation.

- **A** is wrong. It creates a promise without proof.
- **B** is correct. Attention is a limited resource.
- **C** is wrong. One benchmark is weak evidence.
- **D** is wrong. You would miss real progress.
