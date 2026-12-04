# Curriculum map

20 modules, 137 submodules, 286 topics and 3,141 learning points (2,971 of them required).

```mermaid
flowchart LR
  S0["Senior Software Engineer"]
  S1["Python Developer"]
  S2["Data & ML Engineer"]
  S3["Deep Learning Engineer"]
  S4["LLM Engineer"]
  S5["AI Application Engineer"]
  S6["Production AI Engineer"]
  S0 --> S1 --> S2 --> S3 --> S4 --> S5 --> S6
```

## Stage: Python Developer

Think in Python: data model, typing, testing, async I/O and packaging. **Outcome:** You can deliver tested Python tools and services.

| Module | Submodules | Topics | Learning points | Required | Exam questions | Projects |
|---|---|---|---|---|---|---|
| [01 Python Programming for AI Engineering](curriculum/01-python.md) | 13 | 36 | 420 | 399 | 22 | 01 |

## Stage: Data & ML Engineer

The mathematics you need, trustworthy data and classical machine learning. **Outcome:** You can turn data into a validated model and a measured decision.

| Module | Submodules | Topics | Learning points | Required | Exam questions | Projects |
|---|---|---|---|---|---|---|
| [02 Mathematics for Machine Learning](curriculum/02-mathematics.md) | 9 | 20 | 198 | 180 | 19 | 02 |
| [03 Data Analysis and Data Engineering](curriculum/03-data-engineering.md) | 7 | 17 | 183 | 175 | 19 | 02 |
| [04 Machine Learning Fundamentals](curriculum/04-machine-learning.md) | 9 | 17 | 186 | 179 | 19 | 03, 04 |

## Stage: Deep Learning Engineer

Neural networks, PyTorch, language processing and the transformer. **Outcome:** You can train, debug and explain neural networks.

| Module | Submodules | Topics | Learning points | Required | Exam questions | Projects |
|---|---|---|---|---|---|---|
| [05 Deep Learning](curriculum/05-deep-learning.md) | 6 | 16 | 170 | 153 | 18 | 05 |
| [06 NLP and Transformer Architecture](curriculum/06-nlp-transformers.md) | 7 | 12 | 135 | 129 | 18 | 06, 07 |

## Stage: LLM Engineer

How language models work, fail and cost, and how to build dependable software around them. **Outcome:** You can put a model behind a tested, typed and resilient interface.

| Module | Submodules | Topics | Learning points | Required | Exam questions | Projects |
|---|---|---|---|---|---|---|
| [07 Generative AI and LLM Fundamentals](curriculum/07-generative-ai-llms.md) | 5 | 11 | 123 | 119 | 18 | 08 |
| [08 Prompt Engineering and LLM Application Development](curriculum/08-prompt-engineering.md) | 6 | 12 | 137 | 133 | 19 | 08 |

## Stage: AI Application Engineer

Retrieval, frameworks, agents, fine-tuning and the evaluation that holds them together. **Outcome:** You can build AI applications and prove their quality.

| Module | Submodules | Topics | Learning points | Required | Exam questions | Projects |
|---|---|---|---|---|---|---|
| [09 Embeddings, Vector Databases and RAG](curriculum/09-rag-vector-databases.md) | 6 | 14 | 165 | 161 | 19 | 08 |
| [10 AI Frameworks and Ecosystem](curriculum/10-ai-frameworks.md) | 7 | 10 | 105 | 102 | 19 | – |
| [11 AI Agents and Agentic Systems](curriculum/11-ai-agents.md) | 6 | 13 | 136 | 133 | 19 | 10, 11 |
| [12 Fine-Tuning and Model Adaptation](curriculum/12-fine-tuning.md) | 6 | 10 | 111 | 106 | 19 | 12 |
| [13 AI Evaluation and Quality Engineering](curriculum/13-ai-evaluation.md) | 6 | 12 | 130 | 128 | 19 | 09 |

## Stage: Production AI Engineer

Operation, cloud, security, advanced topics, architecture, interviews and the portfolio. **Outcome:** You can design, run and defend production AI systems.

| Module | Submodules | Topics | Learning points | Required | Exam questions | Projects |
|---|---|---|---|---|---|---|
| [14 Production AI Engineering and MLOps](curriculum/14-mlops-production.md) | 7 | 12 | 146 | 144 | 19 | 13 |
| [15 Cloud AI Engineering](curriculum/15-cloud-ai.md) | 7 | 13 | 141 | 140 | 19 | 14 |
| [16 AI Security, Responsible AI and Governance](curriculum/16-ai-security-governance.md) | 6 | 11 | 130 | 128 | 20 | – |
| [17 Advanced AI Engineering](curriculum/17-advanced-ai.md) | 6 | 14 | 138 | 77 | 17 | – |
| [18 AI System Design and Architecture](curriculum/18-ai-system-design.md) | 6 | 12 | 124 | 123 | 19 | 15 |
| [19 AI Engineer Interview and Career Preparation](curriculum/19-interview-preparation.md) | 6 | 13 | 156 | 155 | 18 | – |
| [20 Portfolio and Capstone](curriculum/20-portfolio-capstone.md) | 6 | 11 | 107 | 107 | 18 | 15 |

## Dependencies

| Module | Builds on |
|---|---|
| 01 Python | professional programming experience |
| 02 Mathematics | 01 |
| 03 Data | 01, 02 |
| 04 Machine Learning | 02, 03 |
| 05 Deep Learning | 02, 04 |
| 06 NLP & Transformers | 02, 05 |
| 07 LLM Fundamentals | 02, 06 |
| 08 LLM Applications | 01, 07 |
| 09 RAG | 03, 07, 08 |
| 10 Frameworks | 01, 08, 09 |
| 11 AI Agents | 08, 09, 10 |
| 12 Fine-Tuning | 05, 06, 08 |
| 13 Evaluation | 02, 08, 09, 11 |
| 14 Production & MLOps | 04, 05, 08, 13 |
| 15 Cloud AI | 09, 14 |
| 16 Security & Governance | 08, 09, 11, 15 |
| 17 Advanced AI | 05, 06, 09, 13 |
| 18 AI System Design | 08, 09, 11, 13, 14, 15, 16 |
| 19 Interviews | 01, 18 |
| 20 Portfolio & Capstone | 08, 09, 11, 13, 14, 15, 16, 18 |

## Projects in order

| Project | Type | Level | Modules |
|---|---|---|---|
| [01 Python CLI Expense Analyzer](projects/01-python-expense-analyzer/README.md) | small | Beginner | 01 |
| [02 Exploratory Data Analysis: Late Deliveries](projects/02-data-analysis/README.md) | small | Beginner to intermediate | 02, 03 |
| [03 Machine Learning Prediction API: Monthly Rent](projects/03-ml-prediction-api/README.md) | small | Intermediate | 04 |
| [04 Customer Churn Prediction as a Business Decision](projects/04-customer-churn/README.md) | substantial | Intermediate | 04 |
| [05 Neural Network Image Classifier](projects/05-image-classifier/README.md) | small | Intermediate | 05 |
| [06 Text Classification API: Support Tickets](projects/06-nlp-application/README.md) | small | Intermediate | 06 |
| [07 Transformer-Based Text Application: FAQ Matcher](projects/07-transformer-application/README.md) | small | Intermediate | 06 |
| [08 Document Q&A with RAG: Company Handbook](projects/08-rag-application/README.md) | flagship | Intermediate to advanced | 07, 08, 09 |
| [09 RAG Evaluation System](projects/09-rag-evaluation/README.md) | flagship | Advanced | 13 |
| [10 AI Agent with Tools: Order Assistant](projects/10-ai-agent/README.md) | flagship | Advanced | 11 |
| [11 Multi-Agent Research Workflow](projects/11-multi-agent-workflow/README.md) | small | Advanced | 11 |
| [12 Fine-Tuned Model Experiment](projects/12-fine-tuning/README.md) | small | Advanced | 12 |
| [13 Production AI API with FastAPI](projects/13-production-ai-api/README.md) | substantial | Advanced | 14 |
| [14 Cloud-Deployed RAG Application](projects/14-cloud-ai-deployment/README.md) | substantial | Advanced | 15 |
| [15 Complete AI Engineer Capstone: Service Desk Copilot](projects/15-final-capstone/README.md) | flagship | Expert | 18, 20 |

## All submodules

**01 Python Programming for AI Engineering:** Python fundamentals · Variables and data types · Strings · Collections · Control flow · Functions · Object-oriented Python · Iterators, generators and context managers · Errors, files and data formats · Testing, debugging and logging · Async and concurrency · Performance, memory and packaging · HTTP clients and APIs in Python

**02 Mathematics for Machine Learning:** Notation and numerical thinking · Vectors and geometry · Matrices and linear transformations · Descriptive statistics · Probability · Inferential statistics · Calculus for learning · Optimisation · Information theory

**03 Data Analysis and Data Engineering:** NumPy foundations · pandas core · Data cleaning · Exploration and visualisation · SQL for machine learning · Pipelines and ETL · Data quality, versioning and datasets

**04 Machine Learning Fundamentals:** What machine learning is · The modelling workflow · Features and preprocessing · Generalisation · Linear models and neighbours · Trees and ensembles · Unsupervised learning · Evaluation · Classical ML and LLMs

**05 Deep Learning:** Neural network fundamentals · Learning: backpropagation and optimisation · Making training work · PyTorch fundamentals · Hardware and efficiency · Architectures and transfer

**06 NLP and Transformer Architecture:** Text processing · Tokenisation · Embeddings · Sequence models before transformers · Attention · The transformer · Hugging Face in practice

**07 Generative AI and LLM Fundamentals:** From text to assistant · Controlling generation · Embeddings and semantic similarity · Limitations · Choosing and hosting models

**08 Prompt Engineering and LLM Application Development:** Prompt foundations · Structured output · Tool calling · Context engineering · Managing prompts as software · Reliability, latency and cost

**09 Embeddings, Vector Databases and RAG:** Embeddings for retrieval · Document ingestion · Vector indexes and databases · Retrieval · Generation with evidence · Evaluation and operations

**10 AI Frameworks and Ecosystem:** The landscape by layer · Hugging Face libraries · Orchestration frameworks · Model access · Running open models · Service frameworks · Cloud AI platforms

**11 AI Agents and Agentic Systems:** Agent foundations · Tools and actions · State and memory · Orchestration · Control and safety · Evaluation and operations

**12 Fine-Tuning and Model Adaptation:** Deciding to fine-tune · Datasets · Parameter-efficient methods · Training · Evaluation · Deployment and responsibility

**13 AI Evaluation and Quality Engineering:** Thinking in evaluations · Datasets and ground truth · Metrics · Human and model judges · Comparing and gating · Continuous evaluation

**14 Production AI Engineering and MLOps:** Serving models · Versioning and experiment management · Pipelines and automation · Release strategies · Monitoring and drift · GPU and scale · Reliability and observability

**15 Cloud AI Engineering:** Cloud AI architecture · Compute · Data services · Identity, secrets and networking · Operations · Security and resilience · Delivery

**16 AI Security, Responsible AI and Governance:** Security foundations for AI · Attacks on LLM systems · Defence in depth · Responsible AI · Privacy · Governance

**17 Advanced AI Engineering:** Document intelligence · Vision · Speech and video · Advanced retrieval and knowledge · Efficient and local models · Reasoning and new architectures

**18 AI System Design and Architecture:** Requirements and framing · Estimation · Core architectures · Quality attributes · Evaluation and operations by design · Interview scenarios

**19 AI Engineer Interview and Career Preparation:** Understanding the process · Coding interviews · Theory interviews · LLM system interviews · Design and incident interviews · Presenting yourself

**20 Portfolio and Capstone:** Portfolio strategy · Foundation projects · Language projects · Agent and model projects · Production projects · The capstone
