# Answer key — Module 15: Cloud AI Engineering

## Question 1: D

*Which set contains equivalent object storage services?*

Think in roles first. The name is then easy to look up.

- **A** is wrong. They are a queue, a secret store and a container platform.
- **B** is wrong. They belong to three different categories.
- **C** is wrong. They are database services.
- **D** is correct. All three store objects in buckets or containers.

## Question 2: D

*The model you selected is not offered in the region where customer data must stay. What is the correct next step?*

Check region availability, quotas and retirement dates before you design around a model.

- **A** is wrong. Proprietary weights are not available.
- **B** is wrong. Prompts often contain personal data.
- **C** is wrong. Processing outside the region may already break contracts and law.
- **D** is correct. Availability and residency are hard constraints.

## Question 3: C

*What does provisioned throughput buy you?*

Find the break-even with your real hourly profile, not with the daily average.

- **A** is wrong. The model is the same.
- **B** is wrong. Capacity is defined and limited.
- **C** is correct. You pay whether you use it or not.
- **D** is wrong. Only with high utilisation.

## Question 4: D

*An internal tool with a small model is used about 50 times a day. Which compute option is most economical?*

Check that the cold start is acceptable for the users.

- **A** is wrong. It would be idle nearly all the time.
- **B** is wrong. It is far too much capacity.
- **C** is wrong. It costs money without work.
- **D** is correct. You pay almost only for use.

## Question 5: D

*A serverless function calls an LLM for 40 seconds on average, at 100 parallel users. Costs are surprisingly high. Why?*

Use high-concurrency containers for I/O-heavy work, or make long work asynchronous.

- **A** is wrong. They can.
- **B** is wrong. Tokens are independent of the platform.
- **C** is wrong. It charges per token or capacity.
- **D** is correct. An async container could handle many waiting calls in one instance.

## Question 6: B

*Which situation justifies Kubernetes for an AI product best?*

The platform should be the simplest one that meets the requirements.

- **A** is wrong. Operating effort would dominate.
- **B** is correct. Its flexibility is used and the skills exist.
- **C** is wrong. A managed container service is simpler.
- **D** is wrong. It needs no cluster.

## Question 7: C

*Files arrive in object storage and must be processed reliably. Which design is the most robust?*

Events can be delivered twice and out of order. Use object version or hash as the idempotency key.

- **A** is wrong. It is not automated.
- **B** is wrong. Long processing causes timeouts.
- **C** is correct. It absorbs peaks, repeats safely and keeps failures visible.
- **D** is wrong. It becomes slow, misses updates of existing files and needs its own failure handling.

## Question 8: B

*Which question is most important before adopting a managed RAG service?*

Test with your own difficult documents and look at export options.

- **A** is wrong. Storage is a small part of the cost, and the two services do different jobs.
- **B** is correct. Without both, it is unsuitable for confidential content.
- **C** is wrong. It is not a criterion for operation.
- **D** is wrong. Size does not guarantee quality.

## Question 9: B

*How should a container authenticate to a managed model service in the same cloud?*

Remove long-lived keys wherever the platform offers identities.

- **A** is wrong. Network position is not an identity.
- **B** is correct. There is no stored secret, and credentials are short-lived.
- **C** is wrong. It gives unlimited rights.
- **D** is wrong. Anyone with the image and the start procedure has the key.

## Question 10: D

*GitHub Actions deploys to the cloud with a key created three years ago. What is the best improvement?*

After the change, delete the old key and check the audit log for its past use.

- **A** is wrong. It changes nothing.
- **B** is wrong. It is better than plain text, but the credential remains long-lived and broad.
- **C** is wrong. It doubles the exposure.
- **D** is correct. A leaked token is soon useless, and its scope is narrow.

## Question 11: B

*A service role may call "all models" and read "all buckets". The application is attacked through prompt injection with a file tool. What would have limited the damage most?*

Cloud permissions are the last line of defence when the model is manipulated.

- **A** is wrong. It is unrelated.
- **B** is correct. The manipulated call would have been denied.
- **C** is wrong. It can be bypassed.
- **D** is wrong. It only documents the damage.

## Question 12: A

*What does a private endpoint for a model API NOT do?*

Combine network controls with identity, policy and logging.

- **A** is correct. Authorisation and data policy remain your task.
- **B** is wrong. This is how clients find it.
- **C** is wrong. This is possible with it.
- **D** is wrong. This is its purpose.

## Question 13: B

*Which resource often causes cost although nobody uses it?*

List minimum sizes and fixed prices of each service in the design phase.

- **A** is wrong. It costs almost nothing.
- **B** is correct. It is billed per hour and not per request.
- **C** is wrong. No calls mean no token cost.
- **D** is wrong. It is only text.

## Question 14: D

*Model calls return HTTP 429 at peak times, but the monthly budget is only 20% used. What is the cause?*

Smooth the load with queues, reduce tokens, request quota, or distribute over regions or models if allowed.

- **A** is wrong. It does not cause 429.
- **B** is wrong. Quotas do not depend on your budget use.
- **C** is wrong. It would give other errors.
- **D** is correct. Short peaks exceed tokens or requests per minute.

## Question 15: A, C

*A team logs every full prompt and answer in the cloud logging service. Which two problems follow? (Select all that apply)*

Log metadata by default, store content separately with redaction, access control and short retention.

- **A** is correct. Logs are often readable by many people.
- **B** is wrong. Logging does not influence it.
- **C** is correct. Long texts are billed per gigabyte.
- **D** is wrong. This does not happen by itself.

## Question 16: D

*Your recovery time objective is 2 hours. Rebuilding the vector index from documents takes 9 hours. What follows?*

Measure the rebuild time. It grows silently with your data.

- **A** is wrong. Derived data can still take too long to recreate.
- **B** is wrong. It changes quality and still takes time.
- **C** is wrong. It makes recovery impossible.
- **D** is correct. A rebuild does not meet the target.

## Question 17: D

*Why is infrastructure described in code?*

Code review for infrastructure prevents many security and cost mistakes.

- **A** is wrong. Resources still cost money.
- **B** is wrong. It can.
- **C** is wrong. Code describes the desired state; drift and failures need observation.
- **D** is correct. Manual clicks leave no reliable trace.

## Question 18: D

*A Terraform plan shows "destroy and recreate" for the production database because of a renamed parameter. What do you do?*

Protect stateful resources with deletion protection and lifecycle rules, and require plan review.

- **A** is wrong. Terraform then loses track of all resources.
- **B** is wrong. It destroys the database.
- **C** is wrong. The data is lost at night too.
- **D** is correct. Recreating would delete data.

## Question 19: B

*A release contains a new image, a new prompt and a new index. The image is rolled back and answers are wrong. Why?*

Deploy and roll back by release manifest and not by single component.

- **A** is wrong. It does not.
- **B** is correct. The parts of a release must match.
- **C** is wrong. It is unrelated.
- **D** is wrong. They can.
