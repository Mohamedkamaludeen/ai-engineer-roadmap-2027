# Interview questions — Module 13: AI Evaluation and Quality Engineering

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/13-ai-evaluation.md`

## 1. How is testing an AI feature different from testing normal software?

*Beginner · Thinking in evaluations*

**Follow-up questions**

- What stays the same?
- How do you explain a 92% pass rate to a manager?
- Who defines correctness?

**Scenario:** QA asks for a test plan with "expected result" for each input of a writing assistant. What do you deliver?

## 2. How do you create an evaluation dataset from nothing?

*Intermediate · Datasets and ground truth*

**Follow-up questions**

- How many cases are enough?
- How do you avoid writing only easy cases?
- Who owns it?

**Scenario:** You have three days before a pilot. Which 50 cases do you write?

## 3. When do you trust an LLM as a judge?

*Intermediate · Human and model judges*

**Follow-up questions**

- How many human labels do you need?
- What do you do if it finds only half of the failures?
- How do you correct the estimate for judge errors?

**Scenario:** The judge reports a 95% pass rate and your support team reports many bad answers. How do you resolve the contradiction?

## 4. Which metrics do you use for RAG, and what do they tell you together?

*Intermediate · Metrics*

**Follow-up questions**

- Which need reference answers?
- How do you measure abstention?
- What is citation recall?

**Scenario:** Only one number may be shown on the management dashboard. Which one, and what do you put next to it?

## 5. How do you decide whether model B is better than model A?

*Advanced · Comparing and gating*

**Follow-up questions**

- What if they win in different slices?
- How do you handle sampling noise?
- What do you do about multiple comparisons?

**Scenario:** B is 1 point better, 3 times as expensive and has half the p95 latency. Who decides, and what information do you give them?

## 6. How do you put AI evaluation into CI/CD?

*Intermediate · Comparing and gating*

**Follow-up questions**

- How do you handle provider outages in CI?
- How long may it take?
- How do you stop people from ignoring it?

**Scenario:** The gate fails on Friday for a change that fixes an urgent customer problem. What happens?

## 7. Explain error analysis and why you do it first.

*Intermediate · Thinking in evaluations*

**Follow-up questions**

- How many traces?
- Who should read them?
- When do you automate?

**Scenario:** Your team built 14 metrics, and nobody knows what to do next. How do you restart?

## 8. How do you evaluate safety without giving false confidence?

*Advanced · Comparing and gating*

**Follow-up questions**

- How do you treat a single success?
- What about multilingual attacks?
- How often do you repeat it?

**Scenario:** A customer's security team asks for proof that your assistant "cannot be jailbroken". What do you answer?

## 9. Which signals do you monitor in production to notice quality problems?

*Beginner · Continuous evaluation*

**Follow-up questions**

- How do you detect a silent provider change?
- How do you protect privacy?
- What is a useful alert threshold?

**Scenario:** Since Tuesday, users ask the same question again more often, and all technical metrics are green. What do you do?

## 10. How large must an evaluation set be?

*Advanced · Datasets and ground truth*

**Follow-up questions**

- What if labels are expensive?
- How do repeated runs change the calculation?
- How do you show uncertainty to non-experts?

**Scenario:** A colleague claims a 2-point improvement with 60 cases. What do you show them?
