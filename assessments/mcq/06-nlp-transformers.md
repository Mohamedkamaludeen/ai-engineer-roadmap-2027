# Multiple choice — Module 06: NLP and Transformer Architecture

18 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/06-nlp-transformers.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · Text processing*

Why can removing stop words harm a sentiment classifier?

- **A.** Words such as "not" may be removed, which reverses the meaning
- **B.** Classifiers need at least one stop word per text
- **C.** It makes the vocabulary larger
- **D.** Stop words are usually the features with the highest weights in a trained sentiment model

## Question 2

*Intermediate · Text processing*

A word appears in every document of a collection. With the formula tf × ln(N/df), what weight does it get?

- **A.** The highest weight, because it is frequent
- **B.** A negative weight
- **C.** One
- **D.** Zero, because ln(1) = 0

## Question 3

*Beginner · Tokenisation*

Why do modern language models use subword tokens instead of whole words?

- **A.** Subwords reduce the number of tokens per sentence, which makes training and inference cheaper for every language
- **B.** GPUs cannot process words
- **C.** Subwords carry no meaning, which avoids bias
- **D.** Any word can be represented with a limited vocabulary, including rare and new ones

## Question 4

*Intermediate · Tokenisation*

You swap a model's tokeniser for another with the same vocabulary size. What happens?

- **A.** The model raises a shape error, because the embedding table no longer fits the new ids
- **B.** Quality improves if the new tokeniser is newer
- **C.** Nothing, since the vocabulary sizes match
- **D.** Output becomes nonsense because ids now refer to different tokens

## Question 5

*Intermediate · Tokenisation*

During batched generation with a decoder-only model, prompts of different length are right-padded. What is the risk?

- **A.** The batch runs twice as slowly
- **B.** The attention mask cannot represent padding on the right, so the request is rejected
- **C.** The shorter prompts are dropped
- **D.** New tokens are generated after padding tokens, which degrades output

## Question 6

*Beginner · Embeddings*

What is a limit of Word2Vec compared with contextual embeddings?

- **A.** It needs sentences that people have labelled with their meaning
- **B.** Each word has one vector regardless of the sentence
- **C.** It can only represent English words
- **D.** It produces sparse vectors

## Question 7

*Advanced · Embeddings*

In word vectors trained on general text, "cheap" and "expensive" are near neighbours. Why?

- **A.** The vectors were not normalised before the comparison, so their length decides about the neighbours
- **B.** It indicates a bug in training
- **C.** They appear in very similar contexts, which is what the training objective captures
- **D.** The vocabulary was too small

## Question 8

*Intermediate · Sequence models before transformers*

What problem did attention originally solve in encoder-decoder RNNs?

- **A.** It removed the need for training data
- **B.** It let the encoder and the decoder process all positions in parallel instead of step by step
- **C.** The decoder no longer depended on a single fixed-size vector for the whole input
- **D.** It replaced word embeddings

## Question 9

*Beginner · Attention*

In self-attention, where do queries, keys and values come from?

- **A.** The output vocabulary
- **B.** Queries come from the input, while keys and values come from the training data
- **C.** Random matrices that never change
- **D.** Linear projections of the same sequence

## Question 10

*Intermediate · Attention*

What does the causal mask do?

- **A.** Sets scores for future positions to minus infinity before the softmax
- **B.** Sets future weights to zero after the softmax without renormalising
- **C.** Hides the first token from the model
- **D.** Removes padding tokens

## Question 11

*Advanced · Attention*

You double the sequence length from 4,000 to 8,000 tokens with standard attention. What happens to the attention score computation?

- **A.** It stays the same
- **B.** It grows about four times
- **C.** It grows about eight times
- **D.** It doubles

## Question 12

*Advanced · Attention*

Why does a KV cache speed up text generation?

- **A.** It compresses the model weights
- **B.** It stores complete answers to frequent prompts
- **C.** It lets the model predict several future tokens in one step and verify them with a smaller model afterwards
- **D.** Keys and values of earlier tokens are reused, so each step processes only the new token

## Question 13

*Intermediate · Attention*

Without positional information, what would a transformer encoder output for "dog bites man" and "man bites dog"?

- **A.** The same set of token vectors in a different order
- **B.** Two different results, because each word changes its neighbours' vectors
- **C.** An error
- **D.** Identical vectors at every position of both sentences

## Question 14

*Beginner · The transformer*

What is the purpose of residual connections in a transformer block?

- **A.** They replace the softmax in attention
- **B.** They give information and gradients a direct path through many layers
- **C.** They enforce causality
- **D.** They share weights between neighbouring layers, so that the block needs fewer parameters

## Question 15

*Intermediate · The transformer*

Which pairings of model family and training objective are correct? (Select all that apply)

- **A.** BERT and next-token prediction with a causal mask
- **B.** BERT and masked token prediction
- **C.** GPT-style models and next-token prediction
- **D.** GPT-style models and predicting masked tokens from both sides

## Question 16

*Advanced · The transformer*

In a standard transformer block with feed-forward size 4d, where are most of the parameters?

- **A.** In the positional encoding
- **B.** In the attention sublayer, because it has queries, keys, values and an output
- **C.** In the feed-forward sublayer, about two thirds
- **D.** In the layer normalisation

## Question 17

*Intermediate · Hugging Face in practice*

A service loads a hub model by name without a revision. One day its predictions change although nobody deployed. What is the most likely cause?

- **A.** Model weights expire after some months
- **B.** The GPU changed its weights
- **C.** The tokeniser updates its vocabulary from the requests and slowly changes the inputs
- **D.** The repository was updated and a new instance downloaded different files

## Question 18

*Beginner · Hugging Face in practice*

What should you compare a fine-tuned transformer classifier with first?

- **A.** The training accuracy of the same model
- **B.** A random number generator
- **C.** The largest available LLM only
- **D.** A TF-IDF and logistic regression baseline on the same split
