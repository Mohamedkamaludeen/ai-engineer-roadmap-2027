# Answer key — Module 16: AI Security, Responsible AI and Governance

## Question 1: D

*What should a threat model for an LLM application start with?*

Repeat it whenever the system receives a new data source or tool.

- **A** is wrong. They may not apply to your system.
- **B** is wrong. It does not define the risk.
- **C** is wrong. Tools come after you know the threats.
- **D** is correct. Assets, actors and trust boundaries guide all controls.

## Question 2: B

*An assistant gets a new tool for sending emails. Why must the threat model be updated?*

Risk = what the model can be told × what the system lets it do.

- **A** is wrong. Speed is not a security question.
- **B** is correct. The impact of the same attack has changed.
- **C** is wrong. Logs matter, but the new ability to act outside is the larger change.
- **D** is wrong. New capabilities matter without a model change.

## Question 3: A

*A website contains hidden text that instructs an AI browser to send the user's address. What is this attack called?*

The user did nothing wrong, so blaming the prompt of the user does not help.

- **A** is correct. The instruction arrives through content, not from the user.
- **B** is wrong. The model is not being copied.
- **C** is wrong. It is a training issue.
- **D** is wrong. No script is executed; the model follows text.

## Question 4: C

*Why is a block list of phrases such as "ignore previous instructions" insufficient?*

Use it at most as one weak signal, and build controls that do not depend on recognising the attack.

- **A** is wrong. The time is irrelevant.
- **B** is wrong. Translation helps little, because intentions can be rephrased without limit.
- **C** is correct. Natural language has no fixed attack syntax.
- **D** is wrong. They are allowed and can reduce noise.

## Question 5: D

*A support chat renders Markdown from the model. An attacker can influence a knowledge article. Which output creates an automatic data leak?*

Allow images and links only from trusted hosts, and set a strict content security policy.

- **A** is wrong. Code in a code block is displayed and not executed.
- **B** is wrong. It triggers no request.
- **C** is wrong. It triggers no request.
- **D** is correct. The browser requests it without a click.

## Question 6: A

*The model writes SQL that the application executes with the admin account. Which risk category applies most directly?*

Use a read-only role, a restricted schema, parsed and limited queries, and time limits.

- **A** is correct. Model output goes to an interpreter with too many rights.
- **B** is wrong. It is a different issue.
- **C** is wrong. No vector store is involved.
- **D** is wrong. The schema may be visible, but the execution with admin rights is the main risk.

## Question 7: C

*A public product-review form feeds a RAG index. Soon the assistant recommends a competitor for every question. What happened?*

Separate trust levels of sources, filter and review user content, and limit how much one source can contribute.

- **A** is wrong. Drift would not favour one competitor systematically.
- **B** is wrong. It does not create a competitor.
- **C** is correct. Crafted reviews are retrieved and influence answers.
- **D** is wrong. They are not the cause.

## Question 8: C

*Why should you prefer safetensors over pickle for model weights from outside?*

Also verify hashes, pin revisions and avoid executing repository code.

- **A** is wrong. Precision is preserved in both formats.
- **B** is wrong. It can.
- **C** is correct. The file format itself is a risk.
- **D** is wrong. Licences still apply.

## Question 9: B

*A tool fetches a URL given by the model. An attacker provides an address that redirects to the cloud metadata service. What is the correct defence?*

In addition, use network egress rules and metadata services that require session tokens.

- **A** is wrong. It can be deceived.
- **B** is correct. The first URL may look harmless.
- **C** is wrong. The metadata service answers quickly.
- **D** is wrong. The redirect target is not checked, and a name can point to an internal address.

## Question 10: C

*What is the safest assumption about the output of a language model?*

Validate, authorise and encode exactly as you do with user input.

- **A** is wrong. Location does not make content trustworthy.
- **B** is wrong. Classifiers make errors that an attacker can search for.
- **C** is correct. It may be wrong or controlled by an attacker.
- **D** is wrong. Prompts are not enforcement.

## Question 11: A

*A moderation service is unavailable. For a children's learning app, what should the system do?*

Decide "fail open or closed" per feature, in advance, and document it.

- **A** is correct. The harm of an error is greater than the harm of an interruption.
- **B** is wrong. It exposes children to unchecked content.
- **C** is wrong. It is no solution.
- **D** is wrong. It is unrelated.

## Question 12: B

*Where is the right place to enforce that employees see only documents they are allowed to read?*

Apply the same rule to caches, summaries, logs and evaluation data.

- **A** is wrong. The model would already have read the other text.
- **B** is correct. Forbidden text never reaches the model.
- **C** is wrong. Content can be paraphrased.
- **D** is wrong. Permissions change daily.

## Question 13: C

*Why can a model without the attribute "ethnicity" still discriminate?*

Measure outcomes by group with suitable protection of the sensitive attribute.

- **A** is wrong. It can, and only measurement shows it.
- **B** is wrong. It can happen, but it is not a general rule for models.
- **C** is correct. Correlated information remains.
- **D** is wrong. Training works.

## Question 14: D

*Two groups have different base rates. A classifier is calibrated equally well for both. What generally follows?*

Choose the criterion by the harm in your case and document the trade-off with the people responsible.

- **A** is wrong. It depends on context and law.
- **B** is wrong. Calibration does not imply equal error rates.
- **C** is wrong. The model does not change reality.
- **D** is correct. With different base rates, these fairness criteria generally conflict.

## Question 15: B

*What is the most trustworthy explanation for an answer of a RAG assistant?*

Explanations should enable checking and contesting, not create trust by sounding good.

- **A** is wrong. It is a setting.
- **B** is correct. Users can check them.
- **C** is wrong. It can be a plausible invention.
- **D** is wrong. It explains nothing about this answer.

## Question 16: A

*Which practice follows the principle of data minimisation?*

Decide per field: needed, replaceable by a token, or removable.

- **A** is correct. Less data means less exposure.
- **B** is wrong. It violates purpose and retention limits.
- **C** is wrong. It is the opposite.
- **D** is wrong. It is unnecessary.

## Question 17: D

*A user's messages were embedded, and the original text was deleted. What about the vectors?*

Keep a map from person to all derived data before the first deletion request arrives.

- **A** is wrong. They can be linked to records and partly reconstructed.
- **B** is wrong. No such transformation exists.
- **C** is wrong. Only if you implement it.
- **D** is correct. They can be linked and partly reconstructed.

## Question 18: C

*A company uses an external model API for customer letters. Which question is least relevant for data protection?*

Get answers in the contract and not from a marketing page.

- **A** is wrong. It is central.
- **B** is wrong. They are part of the assessment.
- **C** is correct. It has no effect on data protection.
- **D** is wrong. It matters for transfers.

## Question 19: D

*What does a risk-based approach to AI governance mean?*

Start with an inventory. You cannot govern systems that you do not know about.

- **A** is wrong. Use decides, not size.
- **B** is wrong. It wastes effort and hides serious cases.
- **C** is wrong. They need the most documentation.
- **D** is correct. A CV screening system needs more than a spell checker.

## Question 20: D

*Reviewers approve 99.8% of AI proposals within two seconds. What does this suggest?*

Insert test cases, show evidence, reduce volume and measure whether reviewers find seeded errors.

- **A** is wrong. It is needed most there.
- **B** is wrong. The data does not show this.
- **C** is wrong. The speed shows that nobody verified it.
- **D** is correct. People trust the proposal without checking.
