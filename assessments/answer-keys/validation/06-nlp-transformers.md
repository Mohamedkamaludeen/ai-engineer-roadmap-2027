# Validation answers — Module 06: NLP and Transformer Architecture

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Text processing

### Preparing text

1. *Explain:* What is the difference between stemming and lemmatisation?

   **Expected:** Stemming cuts endings with rules and may create non-words ("studies" → "studi"). Lemmatisation uses vocabulary and grammar to return a dictionary form ("study").

2. *Do:* Remove stop words from "this is not a good product" with a common list and discuss the result.

   **Expected:** "good product". The negation is lost and the sentiment reverses.

### Classical representations

1. *Explain:* Why does TF-IDF reduce the weight of common words?

   **Expected:** The inverse document frequency factor is small for words that occur in most documents, because they do not help to tell documents apart.

2. *Do:* Compute the smoothed-free IDF, ln(N/df), for a word in 10 of 1,000 documents and for one in all 1,000.

   **Expected:** ln(100) ≈ 4.61 and ln(1) = 0.

## 2. Tokenisation

### Subword tokenization

1. *Explain:* Why do models sometimes fail at counting letters in a word?

   **Expected:** The input is subword ids, not letters. The model sees "straw" + "berry" as two symbols and must have learned their spelling indirectly.

2. *Do:* Tokenise one sentence in English and in another language you know and compare token counts.

   **Expected:** Languages with less training data for the tokeniser usually need more tokens for the same content, so they cost more and fill the context sooner.

3. *Do:* Apply two merge steps of byte-pair encoding to "low low lower".

   **Expected:** Pairs (l,o) and (o,w) each occur three times. Merging "l"+"o" gives "lo", then "lo"+"w" gives "low".

### Batching sequences

1. *Explain:* Why does padding need an attention mask?

   **Expected:** Padding tokens carry no content. Without the mask, real tokens would attend to them and results would depend on the longest sequence in the batch.

2. *Do:* Batch two sentences of different length and print the attention mask.

   **Expected:** The shorter sentence has zeros where padding was added.

## 3. Embeddings

### Word and contextual embeddings

1. *Explain:* "Bank" has one vector in Word2Vec. How is this different in BERT?

   **Expected:** A static embedding mixes all senses in one vector. A contextual model computes the vector from the whole sentence, so river bank and savings bank differ.

2. *Do:* Train or load small word vectors and list the five nearest neighbours of one word.

   **Expected:** Neighbours share context, so antonyms such as "good" and "bad" often appear close together.

## 4. Sequence models before transformers

### Recurrent networks

1. *Explain:* Why could an RNN encoder-decoder not translate long sentences well?

   **Expected:** The whole sentence had to be compressed into one fixed-size vector. Early information faded, which motivated attention over all encoder states.

2. *Do:* Train a small GRU on a toy task such as detecting whether a sequence contains a given symbol, and increase the length.

   **Expected:** Accuracy falls or training slows as the distance to the relevant symbol grows.

## 5. Attention

### Attention mechanism

1. *Explain:* Why are attention scores divided by √d?

   **Expected:** For larger d, dot products have larger variance, so softmax saturates and gradients vanish. Scaling keeps the variance near one.

2. *Do:* For a sequence of 6 tokens and head size 8, give the shapes of Q, the score matrix and the output.

   **Expected:** (6, 8), (6, 6) and (6, 8).

### Multi-head attention and position

1. *Explain:* Why does a transformer need positional information?

   **Expected:** Self-attention treats its input as a set. Without positions, "dog bites man" and "man bites dog" give the same representations, only reordered.

2. *Do:* Show that shuffling input tokens without positional encoding shuffles the outputs in the same way.

   **Expected:** The outputs are equal up to the same permutation.

## 6. The transformer

### Transformer architecture

1. *Explain:* What does the feed-forward sublayer do that attention does not?

   **Expected:** Attention mixes information between positions. The feed-forward network transforms each position independently and holds most of the parameters.

2. *Do:* Estimate the parameters of one block with d = 768 and a feed-forward size of 3072, ignoring biases and norms.

   **Expected:** Attention 4 × 768² ≈ 2.36 M, feed-forward 2 × 768 × 3072 ≈ 4.72 M, total about 7.1 M.

### Model families

1. *Explain:* Why is BERT not used to write long text?

   **Expected:** It is trained to fill in masked tokens using both left and right context. Generation must proceed from left to right without seeing the future.

2. *Apply:* Choose a family for: sentiment at high volume, open-ended chat, translation with a fixed pair of languages, semantic search.

   **Expected:** Encoder-only classifier; decoder-only model; encoder-decoder or decoder-only; a sentence-embedding encoder.

## 7. Hugging Face in practice

### Using pretrained models

1. *Explain:* Why pin a model revision in production?

   **Expected:** The default branch of a repository can change. A pinned commit guarantees the same weights, tokeniser and configuration in each deployment.

2. *Do:* Load a small sentiment model without the pipeline helper and reproduce the pipeline's output.

   **Expected:** Tokenise, run the model, apply softmax to the logits and map the argmax with `id2label`. The scores match.

### Fine-tuning a classifier

1. *Explain:* A fine-tuned transformer beats TF-IDF by 0.6 points. Do you deploy it?

   **Expected:** Not automatically. Compare latency, cost, stability and errors on important segments. The small gain may not be worth a GPU or a slower service.

2. *Do:* Fine-tune a small encoder on a few thousand examples and report macro F1 against the baseline.

   **Expected:** The report shows both scores on the same test set, with training time and inference latency.
