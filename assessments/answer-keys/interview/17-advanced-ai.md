# Interview answers — Module 17: Advanced AI Engineering

## 1. Design an invoice-processing pipeline.

**Short answer (what must be in the first 30 seconds):** Ingest, classify, extract text or OCR, extract fields with a schema and evidence, validate with business rules, route exceptions to people, store with audit trail, and learn from corrections.

**Detailed answer:** Digital PDFs skip OCR. A model extracts fields with page and quote. Code verifies sums, tax, dates, supplier and duplicates. Documents that pass all checks are processed automatically, and the others go to a review screen that highlights the problem. I measure accuracy per field, the automation rate at fixed accuracy and time per exception.

**Be ready for:** How do you handle 30-page invoices? What if the supplier changes the bank account? When do you use a cloud service?

## 2. When would you use a vision-language model and when a specialised vision model?

**Short answer (what must be in the first 30 seconds):** A general model for quick start, varied questions and interpretation. A specialised model for high volume, exact positions, stable results and low latency.

**Detailed answer:** I build a small labelled set and compare both, including cost per image. Often the general model labels data that trains the specialised one. Weaknesses such as counting and small details are tested explicitly. Privacy can decide the hosting.

**Be ready for:** How does resolution affect cost? How do you check hallucinated details? What is grounding?

## 3. How do you build a voice assistant that feels natural?

**Short answer (what must be in the first 30 seconds):** Stream every step, keep the time to the first sound low, handle interruptions, and use short spoken answers.

**Detailed answer:** The budget is split over end-of-speech detection, recognition, first model token, first audio and network. The assistant must stop when the user speaks, remember what was really said, confirm critical values such as dates, and switch to a person when needed. Evaluation includes word errors for names and numbers, task success and the length of pauses.

**Be ready for:** What changes on a phone line? How do you test accents? What about background noise?

## 4. When is Graph RAG better than vector RAG?

**Short answer (what must be in the first 30 seconds):** For relations over several steps and for questions about the whole collection, if the domain has stable entities and the benefit justifies extraction and maintenance.

**Detailed answer:** I collect real questions and mark those that hybrid search with iteration cannot answer. If they need relations, I start with a small schema and reliable sources, keep links to the source text, and evaluate extraction quality, since wrong edges create confident wrong answers. Often a relational table with the important relations is sufficient.

**Be ready for:** How do you update the graph? How do you resolve entities? How do you evaluate it?

## 5. Why and how would you use small language models?

**Short answer (what must be in the first 30 seconds):** For narrow, high-volume tasks with strict cost, latency or privacy needs, usually after tuning and with a fallback to a larger model.

**Detailed answer:** The large model creates a baseline and labelled data. A small model is tuned and compared on the same set. Confidence signals, such as agreement of two samples or failed validation, send difficult cases upward. I monitor the share of fallbacks and quality of both routes, because the input mix changes.

**Be ready for:** How small is small? What do you lose? How do you manage many small models?

## 6. What do you consider when you bring a model to mobile devices?

**Short answer (what must be in the first 30 seconds):** Model size, memory, speed, battery, device variety, update strategy, privacy, and behaviour when the device is too weak.

**Detailed answer:** I define the minimum device and test under heat and low battery. The model is downloaded separately with versions and checksums. The feature works with a smaller model or the cloud if the device is unsuitable. Quantisation is evaluated on the real runtime, since results differ between accelerators. Models on devices can be extracted, so they must contain no secrets.

**Be ready for:** Which runtimes do you know? How do you evaluate in the field? How do you roll back?

## 7. Explain multimodal RAG and its difficulties.

**Short answer (what must be in the first 30 seconds):** Retrieval and answers use text, tables, images and pages. Difficulties are representation, evaluation, cost and citations.

**Detailed answer:** Options are text descriptions of images, joint embeddings, or visual retrieval of whole pages. I separate tables as data because text descriptions lose numbers. The answer step needs the original image, not only its description. The evaluation contains questions that depend on figures and checks whether the right page was found and read correctly.

**Be ready for:** What do you store? How do you cite a chart? How do you keep costs under control?

## 8. How do reasoning models change application design?

**Short answer (what must be in the first 30 seconds):** They move effort from prompt tricks to clear goals, verification and budgets. They add latency and cost, so they need routing and good progress feedback.

**Detailed answer:** Instructions describe the goal and constraints instead of every step. Long calls are asynchronous or show progress. I limit the budget and verify results with tests or rules. Simple tasks stay with faster models. I do not treat displayed reasoning as an explanation.

**Be ready for:** How do you choose the budget? How do you evaluate the benefit? When is it harmful?

## 9. What is distributed inference, and when do you need it?

**Short answer (what must be in the first 30 seconds):** Running one model over several accelerators because it does not fit or is too slow on one. You need it for very large models or strict throughput goals.

**Detailed answer:** Tensor parallelism splits each layer and needs fast interconnects. Pipeline parallelism splits by layers and adds latency. Separate prefill and decode pools avoid mutual disturbance. Before that, I check quantisation, a smaller model or a managed service, because distributed serving adds failure modes and operating work.

**Be ready for:** Why is the interconnect important? What happens if one GPU fails? How do you measure efficiency?

## 10. How do you keep up with AI without wasting your time?

**Short answer (what must be in the first 30 seconds):** Use your evaluation set as a filter, follow few good sources, schedule time, and classify news as adopt, observe or ignore.

**Detailed answer:** New models are tested on my cases within an hour because the harness exists. For techniques, I read the claim, baselines, costs and limits, and try a small reproduction if it fits a known problem. I write short notes so that the team benefits. Most news changes nothing for a product this month.

**Be ready for:** Give an example that you ignored and why. How do you share knowledge? How do you read a paper?
