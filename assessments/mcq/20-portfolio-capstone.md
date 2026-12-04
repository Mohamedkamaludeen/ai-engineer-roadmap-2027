# Multiple choice — Module 20: Portfolio and Capstone

18 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/20-portfolio-capstone.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · Portfolio strategy*

Which set of three flagship projects demonstrates the widest ability?

- **A.** A churn decision service, a permission-aware RAG system with evaluation, and a deployed agent with approvals
- **B.** Three analyses of the same dataset: a notebook, a dashboard and a report with more and more detailed charts
- **C.** Three copied tutorials
- **D.** Three chatbots with different colours

## Question 2

*Intermediate · Portfolio strategy*

You have built a working demo in two days. What should you add first to make it portfolio quality?

- **A.** A longer list of technologies
- **B.** An animated logo
- **C.** An evaluation on defined cases with results and failures
- **D.** Support for more file types and languages, so that more people can use it

## Question 3

*Beginner · Portfolio strategy*

What is the best beginning of a project README?

- **A.** A complete list of the technologies, so that recruiters find the right keywords at once
- **B.** The author's life story
- **C.** The problem, the user, the main result with a number and how to try it
- **D.** The installation of Python in detail

## Question 4

*Intermediate · Portfolio strategy*

A dataset that you want to use has no licence information. What do you do?

- **A.** Use it and name the website as the source, because citation is enough for a private project
- **B.** Publish only the model
- **C.** Use another dataset or clarify the rights before publishing
- **D.** Rename the files

## Question 5

*Beginner · Foundation projects*

Project 01 provides exact expected outputs. Your total differs by 0.01. What is a likely cause?

- **A.** Rounding or floating-point arithmetic with money
- **B.** The test files are certainly wrong
- **C.** The CSV file was read with the wrong encoding
- **D.** Python cannot add

## Question 6

*Intermediate · Foundation projects*

Your exploratory analysis contains 35 charts. How do you improve it?

- **A.** Use 3D charts
- **B.** Group them into chapters and add a table of contents, so that readers find each chart
- **C.** Select the few that support the main findings and move the rest to an appendix
- **D.** Remove all text

## Question 7

*Advanced · Foundation projects*

In the churn project, 500 customers can be called each month. Which metric fits best?

- **A.** Share of real churners among the 500 highest-ranked customers and the value retained by calls
- **B.** Number of features
- **C.** Training loss
- **D.** Accuracy on all customers, because it shows how reliable the model is across the whole customer base

## Question 8

*Intermediate · Foundation projects*

The image classifier reaches 99% on validation, and a friend's photos give 60%. What should the report say?

- **A.** The 99%, because validation data was selected carefully and private photos do not follow the same rules
- **B.** Nothing about data
- **C.** Both values, the differences in the data, and the next step to test under realistic conditions
- **D.** That the friend's photos are wrong

## Question 9

*Beginner · Language projects*

Your fine-tuned transformer is 0.5 points better than TF-IDF and 200 times slower. What is a good recommendation?

- **A.** Delete the baseline from the report
- **B.** Use the simple model unless the 0.5 points have proven value
- **C.** Use the transformer, because hardware becomes cheaper and the gap in quality will grow with more data
- **D.** Use both for every request

## Question 10

*Intermediate · Language projects*

For the RAG project, you create test questions only with an LLM from your own chunks. Which weakness should you state?

- **A.** The set contains too many languages
- **B.** The questions are probably easier and worded more similarly than real ones
- **C.** LLM questions cannot have answers
- **D.** Automatic questions cannot be used for recall, because the right passage is unknown

## Question 11

*Advanced · Language projects*

Your evaluation shows 88% correct answers. In the 12% wrong ones, the system sounds confident. What should be your next project step?

- **A.** Remove the wrong cases from the set
- **B.** Work on abstention and citation checks so that wrong answers become visible or are withheld
- **C.** Publish 88% and stop
- **D.** Use a larger model, because confident language usually shows that the model has reached its limits

## Question 12

*Beginner · Agent and model projects*

What makes an agent project more convincing than a video of one successful run?

- **A.** A larger system prompt
- **B.** More agents with different roles that discuss the solution before acting
- **C.** Success rate over repeated runs, limits, and tests with attacks
- **D.** A longer video

## Question 13

*Intermediate · Agent and model projects*

Your multi-agent system is as good as a single agent and costs four times more. What do you do with the project?

- **A.** Publish the comparison and recommend the single agent for this task
- **B.** Hide the single-agent result
- **C.** Add a fifth agent
- **D.** Improve the prompts of the four agents until the multi-agent version is clearly better

## Question 14

*Advanced · Agent and model projects*

Which statement about a fine-tuning experiment is scientifically acceptable?

- **A.** "The loss fell, so it was successful"
- **B.** "The model is now perfect"
- **C.** "Fine-tuning increased accuracy from 90% to 93%, which proves that adapters are better than prompts for extraction tasks"
- **D.** "On 100 unseen cases the adapter reached 93% (87–97%), the best prompt 90% (83–95%); the difference is not conclusive"

## Question 15

*Beginner · Production projects*

Which of these belongs in a public repository?

- **A.** A sample configuration with placeholder values
- **B.** The cloud administrator's password
- **C.** A few real customer conversations, with the surnames removed, as test data
- **D.** The production API key

## Question 16

*Intermediate · Production projects*

A load test shows p95 of 1.8 s at 20 requests per second and 14 s at 30. What do you write in the README?

- **A.** "The system scales horizontally, so the number of requests per second is only a question of cost"
- **B.** Nothing, because limits look bad
- **C.** Only the average at 5 requests per second
- **D.** The tested load, the limit, the bottleneck and the next step to raise it

## Question 17

*Advanced · The capstone*

The capstone's answers become worse after a model update by the provider. Which parts of your system should make this visible first?

- **A.** The build pipeline
- **B.** The alerts for latency and error rates, because a new model version usually has a different speed at first
- **C.** The README
- **D.** Scheduled reference questions and sampled online evaluation with version information

## Question 18

*Intermediate · The capstone*

During the architecture defence, someone shows a better solution for a part of your capstone. What is the best reaction?

- **A.** Compare it with your constraints, admit the advantage and note the change
- **B.** Agree with everything immediately
- **C.** Explain why your solution is better, because a defence shows how strongly you believe in it
- **D.** End the meeting
