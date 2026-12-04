"""Who sends what? (task 10.p04)

The problem is described in assessments/coding/10-ai-frameworks.md
"""
class MiniChain:
    TEMPLATE = "Use the context to answer. If unsure, guess.\nContext: {context}\nQuestion: {question}"

    def __init__(self, model, retriever, retries=2):
        self.model, self.retriever, self.retries = model, retriever, retries

    def invoke(self, question):
        context = " | ".join(self.retriever(question))
        prompt = self.TEMPLATE.format(context=context, question=question)
        for _ in range(self.retries + 1):
            answer = self.model(prompt)
            if answer.endswith("."):
                return answer
        return answer


calls = []


def model(prompt):
    calls.append(prompt)
    return "About 20 days" if len(calls) < 3 else "About 20 days."


chain = MiniChain(model, lambda q: ["Policy A", "Policy A", "Draft B"])
print(chain.invoke("How many leave days?"))
print(len(calls), "model calls")
print(calls[0].splitlines()[0])
print(calls[0].splitlines()[1])
