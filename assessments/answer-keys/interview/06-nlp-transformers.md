# Interview answers — Module 06: NLP and Transformer Architecture

## 1. Explain self-attention step by step.

**Short answer (what must be in the first 30 seconds):** Each token creates a query, key and value. Queries are compared with all keys, scores are scaled and normalised, and the output is a weighted sum of values.

**Detailed answer:** With X of shape (n, d), compute Q = XW_q, K = XW_k, V = XW_v. Scores QKᵀ/√d_k have shape (n, n). After optional masking, softmax over the last axis makes each row sum to one, and multiplying by V gives (n, d_v). Every output position is a mixture of all visible positions, with weights that depend on content.

**Be ready for:** Why divide by √d_k? What changes in cross-attention? What is the memory cost for n = 100,000?

## 2. Why multiple heads instead of one large head?

**Short answer (what must be in the first 30 seconds):** Several smaller heads can attend to different relationships at once at the same total cost.

**Detailed answer:** Each head has its own projections of size d/h, so one may follow syntax while another follows coreference or recent tokens. A single softmax gives a single pattern per token, which averages competing relationships. Outputs are concatenated and projected. Many heads turn out to be redundant, which is why grouped-query attention shares keys and values across heads to reduce cache memory.

**Be ready for:** What are the shapes after splitting? What is grouped-query attention? Can heads be pruned?

## 3. Compare encoder-only, decoder-only and encoder-decoder models.

**Short answer (what must be in the first 30 seconds):** Encoders read the full input at once and suit understanding. Decoders generate left to right. Encoder-decoders map one sequence to another.

**Detailed answer:** Encoders such as BERT are efficient for classification, tagging, reranking and embeddings. Decoder-only models are general because any task can be phrased as text continuation, and they scale well. Encoder-decoders remain strong for translation and speech. In production, a small encoder often handles classification and reranking beside a large decoder that writes the answer.

**Be ready for:** Why have decoder-only models become dominant? Can a decoder produce embeddings? Where does Whisper fit?

## 4. How does byte-pair encoding work and which problems does it cause?

**Short answer (what must be in the first 30 seconds):** Start from bytes or characters and repeatedly merge the most frequent adjacent pair until the vocabulary is full.

**Detailed answer:** Frequent words become single tokens and rare ones are split, so nothing is out of vocabulary. Problems: token counts vary strongly between languages and formats, digits are split inconsistently, spelling tasks are hard, and a trailing space can change the tokens. All of this affects cost, chunk sizes and context limits, so always measure in tokens with the correct tokeniser.

**Be ready for:** Why byte-level? What are special tokens? Why can user text containing special-token strings be dangerous?

## 5. Why did transformers replace RNNs?

**Short answer (what must be in the first 30 seconds):** They process all positions in parallel in training and connect distant tokens directly.

**Detailed answer:** An RNN needs n sequential steps, and information between distant tokens passes through every intermediate state. Attention links any two tokens in one step, and computation maps well to GPUs. The price is quadratic cost in length and the need for positional information. State-space models and linear attention try to recover linear scaling, sometimes as hybrids with attention.

**Be ready for:** What do RNNs still do well? What is the inference cost per token for each? Why did scaling favour transformers?

## 6. What is the KV cache, and how do you estimate its size?

**Short answer (what must be in the first 30 seconds):** It stores keys and values of previous tokens for every layer. Size = 2 × layers × KV heads × head dimension × tokens × batch × bytes.

**Detailed answer:** For 32 layers, 8 KV heads of dimension 128, 8,000 tokens and 2 bytes, one sequence needs about 2 × 32 × 8 × 128 × 8,000 × 2 ≈ 1.05 GB. Concurrency is therefore often limited by cache and not by weights. Techniques include grouped-query attention, quantised cache, paged allocation, prefix sharing and shorter prompts.

**Be ready for:** How does prefix caching relate? Why does the cache make the first token slower than later ones? What happens when memory is full?

## 7. What is the difference between static and contextual embeddings, and which do you use for search?

**Short answer (what must be in the first 30 seconds):** Static gives one vector per word; contextual depends on the sentence. For search, use a sentence-embedding model trained for retrieval.

**Detailed answer:** Averaging token vectors from a raw BERT model gives weak sentence similarity. Sentence-embedding models are trained with contrastive objectives so that related texts are close. Use the pooling, the instruction prefixes and the normalisation the model card prescribes, and evaluate on your own queries.

**Be ready for:** What is contrastive training? Why can a mismatch in query prefix hurt? How long may the input be?

## 8. When is TF-IDF with logistic regression the right answer?

**Short answer (what must be in the first 30 seconds):** For topic-like classification with clear vocabulary, limited data or compute, and a need for speed and explanation.

**Detailed answer:** It trains in seconds, runs in microseconds on a CPU and shows which terms drive each class. It fails when word order, negation, paraphrase or multilingual equivalence matters. It is also the honest baseline: if a transformer is not clearly better, keep the simple model.

**Be ready for:** How do you add n-grams without exploding the size? How do you handle new vocabulary? How would you combine it with embeddings?

## 9. Describe your process for adopting an open model from a hub.

**Short answer (what must be in the first 30 seconds):** Check licence, intended use and training data notes, test on your own evaluation set, review security, pin the revision and measure serving cost.

**Detailed answer:** Read the model card for limits and languages. Prefer safetensors and avoid executing repository code; if it is unavoidable, review it and run it in isolation. Mirror the files internally with hashes. Compare quality on your data, not only public leaderboards, because benchmarks may be contaminated. Load-test with realistic lengths and concurrency.

**Be ready for:** What is remote code risk? How do you compare two models fairly? Who approves the licence?

## 10. Walk through one token's journey through a decoder-only transformer at inference.

**Short answer (what must be in the first 30 seconds):** Id → embedding with position information → repeated blocks of masked attention and feed-forward with residuals and normalisation → final norm → output head → logits → sampling.

**Detailed answer:** With caching, only the newest token passes through the layers, reading cached keys and values. The final hidden state is multiplied by the output matrix, often tied with the embedding table, giving one logit per vocabulary entry. Sampling settings then turn logits into the next id, which is appended, and the loop repeats until a stop token or the length limit.

**Be ready for:** Where is most time spent for the first token and for later ones? What does weight tying save? Where do LoRA adapters apply?
