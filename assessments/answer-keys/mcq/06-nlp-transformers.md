# Answer key — Module 06: NLP and Transformer Architecture

## Question 1: A

*Why can removing stop words harm a sentiment classifier?*

Preprocessing is a modelling decision. Test it on your task instead of applying a standard recipe.

- **A** is correct. Many stop-word lists contain negations.
- **B** is wrong. No such requirement exists.
- **C** is wrong. It makes it smaller.
- **D** is wrong. Most carry little information, but some matter for this task.

## Question 2: D

*A word appears in every document of a collection. With the formula tf × ln(N/df), what weight does it get?*

Libraries often add smoothing so that the weight is small rather than exactly zero.

- **A** is wrong. High term frequency is cancelled by the zero IDF.
- **B** is wrong. df cannot exceed N, so the logarithm is not negative.
- **C** is wrong. No term equals one here.
- **D** is correct. It does not help to distinguish documents.

## Question 3: D

*Why do modern language models use subword tokens instead of whole words?*

Subwords balance vocabulary size against sequence length.

- **A** is wrong. Word tokens would give shorter sequences.
- **B** is wrong. Models process integer ids in any case.
- **C** is wrong. They carry learned meaning and bias.
- **D** is correct. Unknown words are split into known pieces.

## Question 4: D

*You swap a model's tokeniser for another with the same vocabulary size. What happens?*

Treat the tokeniser and weights as one versioned artefact.

- **A** is wrong. Shapes match when the sizes are equal, so it fails silently.
- **B** is wrong. The weights know nothing about the new ids.
- **C** is wrong. Equal size does not mean equal mapping.
- **D** is correct. The embedding table was learned for the original mapping.

## Question 5: D

*During batched generation with a decoder-only model, prompts of different length are right-padded. What is the risk?*

For generation pad on the left and pass the attention mask. For classification with encoders, right padding is normal.

- **A** is wrong. Speed is not the main concern.
- **B** is wrong. The mask can represent both sides; the problem is the position of new tokens.
- **C** is wrong. They are processed, only badly.
- **D** is correct. Generation continues from the last position, so prompts should be left-padded.

## Question 6: B

*What is a limit of Word2Vec compared with contextual embeddings?*

Contextual models compute a new vector for each occurrence.

- **A** is wrong. It learns from raw text.
- **B** is correct. Different senses are averaged together.
- **C** is wrong. It works for any language with text.
- **D** is wrong. Its vectors are dense.

## Question 7: C

*In word vectors trained on general text, "cheap" and "expensive" are near neighbours. Why?*

This matters for semantic search too: a query about refunds may retrieve text that says refunds are not available.

- **A** is wrong. Normalisation does not separate antonyms.
- **B** is wrong. It is expected behaviour.
- **C** is correct. Distributional similarity is not the same as having the same meaning.
- **D** is wrong. Size does not cause this effect.

## Question 8: C

*What problem did attention originally solve in encoder-decoder RNNs?*

Transformers then asked whether recurrence was needed at all if attention was available.

- **A** is wrong. Data is still required.
- **B** is wrong. Recurrence remained sequential until transformers removed it.
- **C** is correct. It can look at all encoder states at each step.
- **D** is wrong. Embeddings are still used.

## Question 9: D

*In self-attention, where do queries, keys and values come from?*

In cross-attention the queries come from one sequence, and the keys and values from another.

- **A** is wrong. The vocabulary is used only at the output head.
- **B** is wrong. All three come from the current sequence; the training data is not consulted at run time.
- **C** is wrong. The projections are learned.
- **D** is correct. Each token produces its own query, key and value.

## Question 10: A

*What does the causal mask do?*

Without it, a language model could copy the next token in training and would learn nothing useful.

- **A** is correct. Their weights become zero, so a token uses only itself and the past.
- **B** is wrong. The remaining weights would not sum to one.
- **C** is wrong. The first token is visible to all positions.
- **D** is wrong. This is the separate padding mask.

## Question 11: B

*You double the sequence length from 4,000 to 8,000 tokens with standard attention. What happens to the attention score computation?*

Optimised kernels reduce memory use but not the quadratic number of comparisons.

- **A** is wrong. The matrix depends on the length.
- **B** is correct. The score matrix has n² entries.
- **C** is wrong. The cost is quadratic and not cubic.
- **D** is wrong. Only the per-token parts, such as the feed-forward layers, double.

## Question 12: D

*Why does a KV cache speed up text generation?*

The price is memory that grows with layers, heads, sequence length and batch size, which often limits concurrency.

- **A** is wrong. That is quantisation.
- **B** is wrong. That is response caching.
- **C** is wrong. That describes speculative decoding, and the roles of the models are reversed.
- **D** is correct. Without it the whole prefix would be recomputed for each token.

## Question 13: A

*Without positional information, what would a transformer encoder output for "dog bites man" and "man bites dog"?*

Positional encodings break this symmetry. Rotary embeddings do it by rotating queries and keys according to position.

- **A** is correct. Self-attention is permutation equivariant.
- **B** is wrong. The neighbours are the same set, so each word gets the same vector as before.
- **C** is wrong. The computation is valid.
- **D** is wrong. The vectors differ by word; they only move with their tokens.

## Question 14: B

*What is the purpose of residual connections in a transformer block?*

The running sum is often called the residual stream.

- **A** is wrong. They are added around sublayers.
- **B** is correct. Each sublayer adds a correction to its input.
- **C** is wrong. The mask does that.
- **D** is wrong. They add no weight sharing.

## Question 15: B, C

*Which pairings of model family and training objective are correct? (Select all that apply)*

The objective explains the strengths: encoders understand complete inputs, and decoders generate.

- **A** is wrong. BERT is bidirectional.
- **B** is correct. It uses context from both sides.
- **C** is correct. It uses left context only.
- **D** is wrong. This would break causal generation.

## Question 16: C

*In a standard transformer block with feed-forward size 4d, where are most of the parameters?*

Mixture-of-experts models modify the feed-forward part because it dominates parameters and compute.

- **A** is wrong. It has few or none.
- **B** is wrong. These four matrices have about 4d² parameters, half of the feed-forward part.
- **C** is correct. It has roughly 8d² parameters against 4d² for attention.
- **D** is wrong. It has only about 2d.

## Question 17: D

*A service loads a hub model by name without a revision. One day its predictions change although nobody deployed. What is the most likely cause?*

Pin the commit hash, mirror the files in your own registry and record a content hash.

- **A** is wrong. They do not expire.
- **B** is wrong. Hardware does not edit weights.
- **C** is wrong. Tokenisers are static.
- **D** is correct. The default branch is mutable.

## Question 18: D

*What should you compare a fine-tuned transformer classifier with first?*

On many classification tasks the classical baseline is within a few points at a tiny fraction of the cost.

- **A** is wrong. This does not show generalisation.
- **B** is wrong. It is too weak to justify the cost.
- **C** is wrong. It may be a useful reference but not the simplest alternative.
- **D** is correct. It shows what the added complexity buys.
