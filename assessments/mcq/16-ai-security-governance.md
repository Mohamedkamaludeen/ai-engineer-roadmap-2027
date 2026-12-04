# Multiple choice — Module 16: AI Security, Responsible AI and Governance

20 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/16-ai-security-governance.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · Security foundations for AI*

What should a threat model for an LLM application start with?

- **A.** A list of the newest published attacks, to check one after the other if they work
- **B.** The size of the model
- **C.** The choice of a guardrail product
- **D.** What needs protection and who could cause harm

## Question 2

*Intermediate · Security foundations for AI*

An assistant gets a new tool for sending emails. Why must the threat model be updated?

- **A.** Email tools make the model slower
- **B.** Injected instructions can now cause external effects, not only wrong text
- **C.** The email tool brings additional personal data into the logs, which is the most important risk here
- **D.** It is needed only if the model changes too

## Question 3

*Beginner · Attacks on LLM systems*

A website contains hidden text that instructs an AI browser to send the user's address. What is this attack called?

- **A.** Indirect prompt injection
- **B.** Model extraction
- **C.** Overfitting
- **D.** Cross-site scripting, because the text runs inside the browser

## Question 4

*Intermediate · Attacks on LLM systems*

Why is a block list of phrases such as "ignore previous instructions" insufficient?

- **A.** It blocks only questions in English at night
- **B.** The list must be translated into every language before it protects the application completely
- **C.** The same intention can be expressed in unlimited ways, languages and encodings
- **D.** Block lists are illegal

## Question 5

*Advanced · Attacks on LLM systems*

A support chat renders Markdown from the model. An attacker can influence a knowledge article. Which output creates an automatic data leak?

- **A.** A code block that contains JavaScript for sending the conversation text to the attacker's server
- **B.** A bold heading
- **C.** A numbered list
- **D.** An image whose address contains conversation text and points to the attacker's server

## Question 6

*Intermediate · Attacks on LLM systems*

The model writes SQL that the application executes with the admin account. Which risk category applies most directly?

- **A.** Improper output handling combined with excessive permissions
- **B.** System prompt leakage
- **C.** Vector and embedding weaknesses
- **D.** Sensitive information disclosure through the prompt that contains the schema

## Question 7

*Advanced · Attacks on LLM systems*

A public product-review form feeds a RAG index. Soon the assistant recommends a competitor for every question. What happened?

- **A.** Embedding drift: the provider changed the model, so reviews became more similar to all questions
- **B.** The context window is too small
- **C.** RAG poisoning through an open write path
- **D.** The reviews contained too many emojis

## Question 8

*Intermediate · Attacks on LLM systems*

Why should you prefer safetensors over pickle for model weights from outside?

- **A.** Pickle files lose precision when they are loaded on another processor, while safetensors does not
- **B.** Pickle cannot store large files
- **C.** Loading pickle can execute arbitrary code, while safetensors stores only tensors
- **D.** Safetensors needs no licence for the model

## Question 9

*Advanced · Attacks on LLM systems*

A tool fetches a URL given by the model. An attacker provides an address that redirects to the cloud metadata service. What is the correct defence?

- **A.** Ask the model if the URL is safe
- **B.** Validate the resolved address at every redirect and block private and link-local ranges
- **C.** Use a shorter timeout only
- **D.** Check that the URL starts with https and that the host name does not contain an IP address

## Question 10

*Beginner · Defence in depth*

What is the safest assumption about the output of a language model?

- **A.** It is safe inside the company network
- **B.** It is safe as soon as a guardrail model has classified it as harmless
- **C.** It is untrusted input for the next component
- **D.** It is safe if the system prompt says so

## Question 11

*Intermediate · Defence in depth*

A moderation service is unavailable. For a children's learning app, what should the system do?

- **A.** Fail closed: show a safe message instead of unmoderated answers
- **B.** Continue without moderation, inform the operators, and check the conversations afterwards
- **C.** Delete all user accounts
- **D.** Switch to a higher temperature

## Question 12

*Advanced · Defence in depth*

Where is the right place to enforce that employees see only documents they are allowed to read?

- **A.** In the system prompt, with a list of the documents that this user may see
- **B.** In the retrieval query with the user's current permissions
- **C.** In a filter that searches the answer for document titles
- **D.** In the training data

## Question 13

*Beginner · Responsible AI*

Why can a model without the attribute "ethnicity" still discriminate?

- **A.** It cannot discriminate
- **B.** Language models always estimate it from the writing style
- **C.** Other features, such as postcode, can act as proxies
- **D.** Without the attribute, training fails

## Question 14

*Advanced · Responsible AI*

Two groups have different base rates. A classifier is calibrated equally well for both. What generally follows?

- **A.** The model must be deleted by law
- **B.** Error rates are equal as well, because calibration is the strictest fairness definition
- **C.** The base rates become equal
- **D.** False positive and false negative rates will differ between groups

## Question 15

*Intermediate · Responsible AI*

What is the most trustworthy explanation for an answer of a RAG assistant?

- **A.** The temperature
- **B.** The source passages that support each claim
- **C.** The model's own description of its reasoning
- **D.** The number of parameters

## Question 16

*Beginner · Privacy*

Which practice follows the principle of data minimisation?

- **A.** Send only the fields to the model that the task needs
- **B.** Keep all prompts in a protected archive, in case they are needed for a later purpose
- **C.** Copy the customer database into the prompt
- **D.** Collect the birth date for a spelling check

## Question 17

*Intermediate · Privacy*

A user's messages were embedded, and the original text was deleted. What about the vectors?

- **A.** They may stay, because numbers without the text cannot be connected with a person
- **B.** They turn into metadata after 30 days
- **C.** They are deleted automatically with the text
- **D.** They must be deleted too, because they are derived personal data

## Question 18

*Advanced · Privacy*

A company uses an external model API for customer letters. Which question is least relevant for data protection?

- **A.** Does the provider keep or use the data for training?
- **B.** Which subprocessors are involved?
- **C.** How many parameters does the model have?
- **D.** In which countries is the data processed?

## Question 19

*Beginner · Governance*

What does a risk-based approach to AI governance mean?

- **A.** Only large models are governed
- **B.** Every system passes the same complete review, so that no risk can be overlooked
- **C.** Risky projects are never recorded
- **D.** Controls depend on the possible harm to people

## Question 20

*Intermediate · Governance*

Reviewers approve 99.8% of AI proposals within two seconds. What does this suggest?

- **A.** Oversight can be removed for high-risk cases
- **B.** The reviewers are highly qualified
- **C.** The system is so accurate that a second look is rarely needed in this process
- **D.** Automation bias: oversight exists on paper and not in fact
