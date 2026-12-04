# Multiple choice — Module 15: Cloud AI Engineering

19 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/15-cloud-ai.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · Cloud AI architecture*

Which set contains equivalent object storage services?

- **A.** Amazon SQS, Azure Key Vault, Cloud Run
- **B.** Amazon Bedrock, Azure SQL, Google Kubernetes Engine
- **C.** Amazon RDS, Azure Cosmos DB, Google BigQuery Storage
- **D.** Amazon S3, Azure Blob Storage, Google Cloud Storage

## Question 2

*Intermediate · Cloud AI architecture*

The model you selected is not offered in the region where customer data must stay. What is the correct next step?

- **A.** Copy the model weights from the provider
- **B.** Ignore the region, because prompts are not data
- **C.** Use another region for the model only, because prompts are processed briefly and never count as stored data
- **D.** Compare approved alternatives in the region and clarify legally whether processing elsewhere is allowed

## Question 3

*Intermediate · Cloud AI architecture*

What does provisioned throughput buy you?

- **A.** A better model
- **B.** Unlimited requests
- **C.** Reserved model capacity with predictable performance for a fixed price
- **D.** A lower price per token, independent of how much of the capacity is used

## Question 4

*Beginner · Compute*

An internal tool with a small model is used about 50 times a day. Which compute option is most economical?

- **A.** A GPU cluster with three nodes
- **B.** Provisioned throughput for a year
- **C.** A large virtual machine running at all times
- **D.** A container or function that scales to zero

## Question 5

*Advanced · Compute*

A serverless function calls an LLM for 40 seconds on average, at 100 parallel users. Costs are surprisingly high. Why?

- **A.** Serverless functions cannot make network calls
- **B.** The platform charges a higher price for the tokens that pass through a function
- **C.** The model charges per function
- **D.** Each function instance is paid for while it only waits for the model

## Question 6

*Intermediate · Compute*

Which situation justifies Kubernetes for an AI product best?

- **A.** A prototype for next week
- **B.** Several GPU and CPU services with different scaling needs and a team that already operates clusters
- **C.** One stateless API that must be available in two zones and scale with the number of requests
- **D.** A static website

## Question 7

*Beginner · Data services*

Files arrive in object storage and must be processed reliably. Which design is the most robust?

- **A.** Sending each file by email to the team
- **B.** Processing inside the upload request
- **C.** Storage event → queue → idempotent worker → dead-letter queue for failures
- **D.** A scheduled script that lists the bucket every minute and processes the files it has not seen

## Question 8

*Intermediate · Data services*

Which question is most important before adopting a managed RAG service?

- **A.** Is it cheaper than keeping the documents in object storage?
- **B.** Can it enforce our document permissions and can we evaluate and control retrieval?
- **C.** Does it have a nice console?
- **D.** Does it offer the newest embedding model with the largest number of dimensions?

## Question 9

*Beginner · Identity, secrets and networking*

How should a container authenticate to a managed model service in the same cloud?

- **A.** Without authentication inside the network
- **B.** With a workload identity or role with minimal permissions
- **C.** With the administrator's password
- **D.** With an API key that is stored encrypted in the image and decrypted at start

## Question 10

*Intermediate · Identity, secrets and networking*

GitHub Actions deploys to the cloud with a key created three years ago. What is the best improvement?

- **A.** Rename the key
- **B.** Store the key in the encrypted secrets of the repository and rotate it once a year
- **C.** Store the key in a second repository
- **D.** Federated identity with short-lived tokens limited to the repository and branch

## Question 11

*Advanced · Identity, secrets and networking*

A service role may call "all models" and read "all buckets". The application is attacked through prompt injection with a file tool. What would have limited the damage most?

- **A.** A faster model
- **B.** A role restricted to one model and one tenant's prefix, with per-user checks in the tool
- **C.** A longer system prompt that forbids the model to read files of other tenants under any circumstances
- **D.** Larger log storage

## Question 12

*Intermediate · Identity, secrets and networking*

What does a private endpoint for a model API NOT do?

- **A.** Decide whether a user is allowed to send certain data to the model
- **B.** Work with private DNS names
- **C.** Allow public access to be switched off
- **D.** Ensure that requests to the model service stay on the provider's private network

## Question 13

*Beginner · Operations*

Which resource often causes cost although nobody uses it?

- **A.** An empty queue
- **B.** A GPU endpoint with at least one instance running
- **C.** A model API with pay-per-token pricing and a high quota
- **D.** A Terraform file

## Question 14

*Intermediate · Operations*

Model calls return HTTP 429 at peak times, but the monthly budget is only 20% used. What is the cause?

- **A.** The prompt contains a spelling mistake
- **B.** The provider reduces the quota of accounts that use only a small part of their budget
- **C.** The region is offline
- **D.** Rate limits per minute, which are independent of the monthly budget

## Question 15

*Advanced · Operations*

A team logs every full prompt and answer in the cloud logging service. Which two problems follow? (Select all that apply)

- **A.** Personal or confidential data is stored in a system with wide access
- **B.** The model becomes slower at reasoning
- **C.** Log ingestion can cost more than expected at high volume
- **D.** The logs retrain the model automatically

## Question 16

*Intermediate · Security and resilience*

Your recovery time objective is 2 hours. Rebuilding the vector index from documents takes 9 hours. What follows?

- **A.** No action is needed, because an index is derived data and can always be created again from the documents
- **B.** Increase the chunk size during the disaster
- **C.** Delete the documents after indexing
- **D.** You need index backups or a second index, or the objective must change

## Question 17

*Beginner · Delivery*

Why is infrastructure described in code?

- **A.** It makes the cloud free
- **B.** Because the console cannot create resources
- **C.** It replaces monitoring, because the code always shows the current state of the system
- **D.** Environments can be reviewed, repeated and recreated

## Question 18

*Advanced · Delivery*

A Terraform plan shows "destroy and recreate" for the production database because of a renamed parameter. What do you do?

- **A.** Delete the state file
- **B.** Apply quickly before someone changes the state
- **C.** Apply the plan at night, after informing users about a short interruption of the service
- **D.** Stop, examine the cause, and use a moved or imported resource or a migration

## Question 19

*Intermediate · Delivery*

A release contains a new image, a new prompt and a new index. The image is rolled back and answers are wrong. Why?

- **A.** The load balancer stores old answers
- **B.** The old image now runs with the new prompt and index
- **C.** The container registry is too small
- **D.** Images cannot be rolled back
