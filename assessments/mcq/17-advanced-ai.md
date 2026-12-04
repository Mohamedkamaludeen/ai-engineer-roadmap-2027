# Multiple choice — Module 17: Advanced AI Engineering

17 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/17-advanced-ai.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · Document intelligence*

A PDF was exported from a word processor. What should you try before OCR?

- **A.** Convert it to audio
- **B.** Send page images to a vision model
- **C.** Print and scan it
- **D.** Extract the embedded text directly

## Question 2

*Intermediate · Document intelligence*

The reference is "total 1,250.00" and OCR returns "total 1,260.00". Character error rate is low. Why can this still be a serious error?

- **A.** Error rates cannot be calculated for numbers
- **B.** One wrong digit changes a business value
- **C.** OCR must never be used for invoices
- **D.** A low rate means the text is unreadable

## Question 3

*Advanced · Document intelligence*

An extraction pipeline processes 85% of documents automatically with 98% field accuracy. After a change, it is 95% automatic. What else must you know?

- **A.** The brand of the scanner
- **B.** Nothing, because higher automation is always better
- **C.** The speed of the new version, because it decides how many documents can be processed in an hour
- **D.** The accuracy on the automatically processed documents

## Question 4

*Beginner · Vision*

Which task is a typical weakness of general vision-language models?

- **A.** Counting many similar objects exactly
- **B.** Answering in complete sentences
- **C.** Describing the general scene
- **D.** Recognising that a photo shows a kitchen

## Question 5

*Intermediate · Vision*

A vision-language model misreads a serial number in a 4K photo. What should you try first?

- **A.** Ask in capital letters
- **B.** Ask the model to read the number character by character and to check its own answer twice
- **C.** Send the same image three times
- **D.** Crop the relevant region and send it at higher effective resolution

## Question 6

*Intermediate · Vision*

12 shelf problems must be detected in 20,000 photos per day with positions and stable results. What is a reasonable production choice?

- **A.** A fine-tuned detection model, with a general model for labelling and unclear cases
- **B.** OCR only
- **C.** Manual inspection of all photos
- **D.** A general vision-language model with a detailed prompt that lists the 12 problems and asks for exact positions

## Question 7

*Intermediate · Speech and video*

What is the word error rate if the reference has 10 words and the output has 1 substitution, 1 deletion and 2 insertions?

- **A.** 80%
- **B.** 20%
- **C.** 40%
- **D.** 33%

## Question 8

*Advanced · Speech and video*

A voice agent feels slow: 0.8 s silence detection, 0.5 s recognition, 1.9 s model until complete answer, 0.6 s speech synthesis. What is the best first improvement?

- **A.** Add a second confirmation question
- **B.** Use a larger recognition model, so that fewer sentences must be repeated by the caller
- **C.** Lengthen the silence detection
- **D.** Stream the model's output into synthesis sentence by sentence

## Question 9

*Beginner · Speech and video*

Which condition is necessary before cloning a person's voice?

- **A.** A GPU
- **B.** At least one hour of audio
- **C.** The person has published recordings under their own name
- **D.** Documented consent for the specific use

## Question 10

*Intermediate · Advanced retrieval and knowledge*

A question can only be answered from a diagram, but the RAG index contains text only. Which approach makes it answerable?

- **A.** Index a description or visual embedding of the diagram and pass the image to a vision-capable model
- **B.** Raise the number of output tokens
- **C.** Increase the chunk size, so that the text before and after the diagram is always in the same chunk as its caption
- **D.** Use BM25 instead of vectors

## Question 11

*Advanced · Advanced retrieval and knowledge*

Which question benefits most from a knowledge graph?

- **A.** "Which of our suppliers are owned by companies that also own our competitors?"
- **B.** "Summarise this page"
- **C.** "Translate this sentence"
- **D.** "Which five passages explain our return policy for electronic products in the most detail?"

## Question 12

*Advanced · Advanced retrieval and knowledge*

Graph extraction creates separate nodes for "IBM", "I.B.M." and "International Business Machines". Which step is missing?

- **A.** Deduplication of text chunks
- **B.** Entity resolution
- **C.** Quantisation
- **D.** Text-to-speech

## Question 13

*Beginner · Efficient and local models*

For which task is a small language model usually a good candidate?

- **A.** Writing a legal opinion across several countries
- **B.** Answering any question about world history
- **C.** Planning a multi-week research project
- **D.** Assigning support messages to ten categories

## Question 14

*Intermediate · Efficient and local models*

What is a real advantage of on-device inference?

- **A.** Battery use falls to zero
- **B.** Updates are immediate for all users
- **C.** It works offline and data can stay on the device
- **D.** It gives the same quality as a cloud model, because the same weights can be used

## Question 15

*Advanced · Efficient and local models*

Speculative decoding brings no speed-up on your workload. What is the most likely reason?

- **A.** Speculative decoding works only for images
- **B.** The small model's proposals are often rejected
- **C.** The temperature is 0
- **D.** The large model is already fast, so that the share of time for decoding is small

## Question 16

*Intermediate · Reasoning and new architectures*

When should you send a request to a reasoning model?

- **A.** Only for greetings
- **B.** When the answer must arrive in 200 ms
- **C.** For every request from paying customers, because their questions are usually more important
- **D.** When the task needs several dependent steps and evaluation shows a benefit

## Question 17

*Advanced · Reasoning and new architectures*

A paper reports that a new architecture beats transformers on one benchmark. What is the best reaction for a product team?

- **A.** Announce the migration to customers
- **B.** Note it, check baselines and cost, and test only if it could improve an important metric of yours
- **C.** Start a migration project early, because the team needs time to learn the new architecture before competitors do
- **D.** Ignore all research forever
