# Interview questions — Module 06: NLP and Transformer Architecture

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/06-nlp-transformers.md`

## 1. Explain self-attention step by step.

*Intermediate · Attention*

**Follow-up questions**

- Why divide by √d_k?
- What changes in cross-attention?
- What is the memory cost for n = 100,000?

**Scenario:** A model appears to ignore an instruction in the middle of a long prompt. How does attention relate to this, and what would you test?

## 2. Why multiple heads instead of one large head?

*Intermediate · Attention*

**Follow-up questions**

- What are the shapes after splitting?
- What is grouped-query attention?
- Can heads be pruned?

**Scenario:** You must reduce serving memory of a decoder model at long context. Which attention design choices matter?

## 3. Compare encoder-only, decoder-only and encoder-decoder models.

*Beginner · The transformer*

**Follow-up questions**

- Why have decoder-only models become dominant?
- Can a decoder produce embeddings?
- Where does Whisper fit?

**Scenario:** A team uses a large LLM for intent detection with 15 labels at 400 requests per second. What do you propose?

## 4. How does byte-pair encoding work and which problems does it cause?

*Intermediate · Tokenisation*

**Follow-up questions**

- Why byte-level?
- What are special tokens?
- Why can user text containing special-token strings be dangerous?

**Scenario:** Costs for Tamil and Arabic users are three times higher than for English users at equal message length. Explain and propose options.

## 5. Why did transformers replace RNNs?

*Intermediate · Sequence models before transformers*

**Follow-up questions**

- What do RNNs still do well?
- What is the inference cost per token for each?
- Why did scaling favour transformers?

**Scenario:** You need to process an endless sensor stream on a small device. Would you use a transformer?

## 6. What is the KV cache, and how do you estimate its size?

*Advanced · Attention*

**Follow-up questions**

- How does prefix caching relate?
- Why does the cache make the first token slower than later ones?
- What happens when memory is full?

**Scenario:** A server handles 30 concurrent chats at 2,000 tokens but fails at 16,000 tokens. Show the reasoning.

## 7. What is the difference between static and contextual embeddings, and which do you use for search?

*Beginner · Embeddings*

**Follow-up questions**

- What is contrastive training?
- Why can a mismatch in query prefix hurt?
- How long may the input be?

**Scenario:** Search quality dropped after "upgrading" the embedding library while keeping the same index. What happened?

## 8. When is TF-IDF with logistic regression the right answer?

*Beginner · Text processing*

**Follow-up questions**

- How do you add n-grams without exploding the size?
- How do you handle new vocabulary?
- How would you combine it with embeddings?

**Scenario:** Legal requires an explanation for every automated email routing decision. How does this influence your choice?

## 9. Describe your process for adopting an open model from a hub.

*Advanced · Hugging Face in practice*

**Follow-up questions**

- What is remote code risk?
- How do you compare two models fairly?
- Who approves the licence?

**Scenario:** A developer proposes a model with an unusual licence that forbids some commercial uses. What do you do?

## 10. Walk through one token's journey through a decoder-only transformer at inference.

*Advanced · The transformer*

**Follow-up questions**

- Where is most time spent for the first token and for later ones?
- What does weight tying save?
- Where do LoRA adapters apply?

**Scenario:** Time to first token is 3 s and each later token takes 15 ms. Which part do you optimise, and how?
