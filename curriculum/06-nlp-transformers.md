# Module 06 — NLP and Transformer Architecture

Follow language modelling from word counts to transformers. Implement tokenisation, attention and a small GPT-style block, then use the Hugging Face ecosystem with a clear picture of what happens inside.

**Stage:** Deep Learning Engineer · **Milestone:** You can draw a transformer block from memory, state every tensor shape and explain why the architecture replaced recurrent networks.

## Learning objectives

- Build text classifiers with classical features and know when they are enough
- Explain subword tokenisation and its effect on cost, multilingual text and model behaviour
- Explain word embeddings, contextual embeddings and how they are trained
- Describe why recurrent models struggled and what attention changed
- Implement scaled dot-product, causal and multi-head attention with correct shapes
- Compare encoder-only, decoder-only and encoder-decoder models and choose between them
- Load, run and fine-tune transformer models with Hugging Face libraries

## Prerequisites

- Module 05: PyTorch tensors, nn.Module, training loops, normalisation and residual connections
- Module 02: dot products, softmax and cross-entropy

## What changes for a software engineer

**You can reuse:**

- Tokenisers are parsers with a vocabulary; treat them as a versioned dependency of the model
- Attention is a soft key-value lookup: queries match keys and return a weighted mix of values

**You need to extend:**

- Text has no fixed schema, so preprocessing decisions change meaning
- Sequence length becomes a capacity-planning dimension because attention cost grows with its square

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Text processing

*Classical NLP is still the fastest route to a solid baseline, and its vocabulary appears in every retrieval system.*

#### Preparing text `Core`

- [ ] Natural Language Processing fundamentals
- [ ] Common NLP tasks: classification, tagging, extraction, generation
- [ ] Text normalization
- [ ] Case folding
- [ ] Unicode and whitespace handling
- [ ] Sentence segmentation
- [ ] Stop words
- [ ] Why removing stop words can change meaning
- [ ] Stemming
- [ ] Lemmatization
- [ ] Part-of-speech tagging and named entities `Important`
- [ ] Language detection `Important`
- [ ] When modern models need no such preprocessing

**Validate yourself:**

1. *Explain:* What is the difference between stemming and lemmatisation?
2. *Do:* Remove stop words from "this is not a good product" with a common list and discuss the result.

#### Classical representations `Core`

- [ ] Vocabulary building
- [ ] Out-of-vocabulary words
- [ ] Bag of Words
- [ ] N-grams
- [ ] TF-IDF
- [ ] Sparse vectors
- [ ] Document similarity with TF-IDF
- [ ] Linear classifiers on text
- [ ] Interpreting top features
- [ ] Limits: no word order and no meaning

**Validate yourself:**

1. *Explain:* Why does TF-IDF reduce the weight of common words?
2. *Do:* Compute the smoothed-free IDF, ln(N/df), for a word in 10 of 1,000 documents and for one in all 1,000.

### 2. Tokenisation

*The tokeniser defines what the model can see. It also defines what you pay for.*

#### Subword tokenization `Core`

- [ ] Tokenization
- [ ] Word, character and subword levels
- [ ] Subword tokenization
- [ ] Byte-pair encoding
- [ ] WordPiece `Important`
- [ ] Unigram and SentencePiece `Important`
- [ ] Byte-level tokenisers
- [ ] Vocabulary size trade-off
- [ ] Special tokens (beginning, end, padding, mask)
- [ ] Chat template tokens
- [ ] Whitespace handling
- [ ] Tokens per word across languages
- [ ] Numbers, code and rare words
- [ ] Tokeniser and model must match

**Validate yourself:**

1. *Explain:* Why do models sometimes fail at counting letters in a word?
2. *Do:* Tokenise one sentence in English and in another language you know and compare token counts.
3. *Do:* Apply two merge steps of byte-pair encoding to "low low lower".

#### Batching sequences `Core`

- [ ] Padding
- [ ] Attention masks
- [ ] Truncation and lost content
- [ ] Left vs right padding for generation
- [ ] Dynamic padding per batch
- [ ] Length bucketing `Important`
- [ ] Maximum sequence length

**Validate yourself:**

1. *Explain:* Why does padding need an attention mask?
2. *Do:* Batch two sentences of different length and print the attention mask.

### 3. Embeddings

*Representing meaning as geometry is the idea behind semantic search, RAG and transformers.*

#### Word and contextual embeddings `Core`

- [ ] Word embeddings
- [ ] The distributional hypothesis
- [ ] Embedding tables as learned lookups
- [ ] Word2Vec
- [ ] Skip-gram and CBOW
- [ ] Negative sampling `Important`
- [ ] GloVe
- [ ] FastText and subwords `Optional`
- [ ] Analogies and their limits
- [ ] Static vs contextual embeddings
- [ ] Sentence embeddings and pooling
- [ ] Bias in embeddings

**Validate yourself:**

1. *Explain:* "Bank" has one vector in Word2Vec. How is this different in BERT?
2. *Do:* Train or load small word vectors and list the five nearest neighbours of one word.

### 4. Sequence models before transformers

*Knowing what RNNs could not do makes the transformer's design obvious.*

#### Recurrent networks `Important`

- [ ] Sequence models
- [ ] RNN
- [ ] Hidden state
- [ ] Backpropagation through time
- [ ] LSTM
- [ ] Gates and cell state
- [ ] GRU
- [ ] Bidirectional models
- [ ] Sequence-to-sequence with an encoder and decoder
- [ ] The fixed-vector bottleneck
- [ ] Sequential computation limits parallelism
- [ ] Where recurrent and state-space ideas return `Advanced`

**Validate yourself:**

1. *Explain:* Why could an RNN encoder-decoder not translate long sentences well?
2. *Do:* Train a small GRU on a toy task such as detecting whether a sequence contains a given symbol, and increase the length.

### 5. Attention

*Attention is the core operation of modern AI. You should be able to write it in ten lines.*

#### Attention mechanism `Core`

- [ ] Attention mechanism
- [ ] Queries, keys and values
- [ ] Scaled dot-product
- [ ] Why divide by the square root of the dimension
- [ ] Self-attention
- [ ] Cross-attention
- [ ] Causal masking
- [ ] Padding masks
- [ ] Attention weight matrix
- [ ] Permutation equivariance
- [ ] Quadratic cost in sequence length

**Validate yourself:**

1. *Explain:* Why are attention scores divided by √d?
2. *Do:* For a sequence of 6 tokens and head size 8, give the shapes of Q, the score matrix and the output.

#### Multi-head attention and position `Core`

- [ ] Multi-head attention
- [ ] Splitting and merging heads
- [ ] Output projection
- [ ] What different heads can learn
- [ ] Positional encoding
- [ ] Sinusoidal encodings
- [ ] Learned positions
- [ ] Rotary position embeddings (RoPE)
- [ ] Position and context extension `Advanced`
- [ ] Multi-query and grouped-query attention `Important`
- [ ] KV cache
- [ ] Flash and sliding-window attention `Advanced`

**Validate yourself:**

1. *Explain:* Why does a transformer need positional information?
2. *Do:* Show that shuffling input tokens without positional encoding shuffles the outputs in the same way.

### 6. The transformer

*Put the pieces together and follow one token from id to next-token probabilities.*

#### Transformer architecture `Core`

- [ ] Transformer architecture
- [ ] Token embeddings
- [ ] Attention sublayer
- [ ] Feed-forward sublayer
- [ ] Residual connections
- [ ] Layer normalisation placement
- [ ] Stacking blocks
- [ ] Encoder and decoder
- [ ] Output head and weight tying
- [ ] Parameter count of a block
- [ ] Mixture-of-experts layers `Advanced`
- [ ] Where computation is spent

**Validate yourself:**

1. *Explain:* What does the feed-forward sublayer do that attention does not?
2. *Do:* Estimate the parameters of one block with d = 768 and a feed-forward size of 3072, ignoring biases and norms.

#### Model families `Core`

- [ ] BERT
- [ ] Masked language modelling
- [ ] GPT-style decoder models
- [ ] Causal language modelling
- [ ] T5 and encoder-decoder models
- [ ] Encoder-only vs decoder-only vs encoder-decoder
- [ ] Sentence transformers
- [ ] Modern encoder updates `Important`
- [ ] Context windows
- [ ] Choosing a family per task

**Validate yourself:**

1. *Explain:* Why is BERT not used to write long text?
2. *Apply:* Choose a family for: sentiment at high volume, open-ended chat, translation with a fixed pair of languages, semantic search.

### 7. Hugging Face in practice

*This ecosystem is the standard library of open models. Use it with the knowledge of what the abstractions hide.*

#### Using pretrained models `Core`

- [ ] Hugging Face ecosystem
- [ ] The model hub and model cards
- [ ] Licences and intended use
- [ ] AutoTokenizer and AutoModel classes
- [ ] Pipelines
- [ ] Task heads
- [ ] Loading with a chosen dtype and device
- [ ] Generation settings
- [ ] Batched inference
- [ ] Pinning model revisions
- [ ] safetensors and remote code risk

**Validate yourself:**

1. *Explain:* Why pin a model revision in production?
2. *Do:* Load a small sentiment model without the pipeline helper and reproduce the pipeline's output.

#### Fine-tuning a classifier `Core`

- [ ] Datasets and mapping functions
- [ ] Tokenising a dataset
- [ ] Data collators
- [ ] Trainer and its arguments
- [ ] Metrics callback
- [ ] Learning rate and epochs for fine-tuning
- [ ] Comparing with the TF-IDF baseline
- [ ] Error analysis by class
- [ ] Saving and reloading
- [ ] Exporting for faster inference (ONNX) `Important`
- [ ] Distillation to smaller models `Advanced`

**Validate yourself:**

1. *Explain:* A fine-tuned transformer beats TF-IDF by 0.6 points. Do you deploy it?
2. *Do:* Fine-tune a small encoder on a few thousand examples and report macro F1 against the baseline.

## Practical exercises

- Train a TF-IDF classifier that is hard to beat, and record its score as the baseline for every neural model
- Train a tiny byte-pair tokeniser on your own text and inspect the merges
- Implement a single-head causal attention layer and prove that future tokens cannot influence the past
- Build Project 06 (Text Classification API) and Project 07 (Transformer Text Application)

## Assessments

- Multiple choice (18 questions): `assessments/mcq/06-nlp-transformers.md`
- Interview questions (10): `assessments/interview/06-nlp-transformers.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/06-nlp-transformers.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/06-nlp-transformers.md`

## Related projects

- Project 06 — Text Classification API: Support Tickets: `projects/06-nlp-application/README.md`
- Project 07 — Transformer-Based Text Application: FAQ Matcher: `projects/07-transformer-application/README.md`

## Completion criteria

- [ ] All 129 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 25 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can draw a transformer block from memory, state every tensor shape and explain why the architecture replaced recurrent networks.
