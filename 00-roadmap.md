---
title: Roadmap
---
# ML Playbook: Roadmap

**Цель:** подготовиться к стажировке ML-инженера / Data Scientist, а также к вакансиям уровня «стажёр Python / AI-разработчик» (backend + LLM, RAG, агенты).

**Формат:** каждая глава пишется по шаблону `templates/chapter.md`. Когда глава готова, в её шапке `status: done`, а здесь ставится галочка.

**Порядок:** номер папки соответствует рекомендуемой очерёдности изучения.

## Этапы

### 1. Python and Tools → `01-python-tools`
- [x] Python: Data Structures and Basic Types → [data-structures](01-python-tools/01_data-structures.md)
- [x] Python: Operators and Expressions → [operators-n-expressions](01-python-tools/02_operators-n-expressions.md)
- [x] Python: Functions (arguments, default values, scope) → [functions](01-python-tools/03_functions.md)
- [x] Python: Control Flow, Iterators and Generators (for, while, iter/next, yield) → [control-flow](01-python-tools/04_control-flow.md)
- [ ] Python: Exceptions, Context Managers and Modules (try/except, with, files, imports)
- [ ] Python: Decorators
- [ ] Python: OOP
- [ ] Python: Type Hints
- [ ] Asynchronous Programming: asyncio, async/await
- [ ] Testing and Code Quality: pytest, code review
- [ ] SQL: SELECT, JOIN, GROUP BY, window functions, indexes
- [ ] NumPy
- [ ] Pandas
- [ ] Matplotlib / Seaborn

### 2. Backend and MLOps → `02-mlops-basics`
- [ ] Git, environments, reproducibility (branches, uv, pyproject.toml)
- [ ] REST API and Client-Server Architecture: HTTP, methods, status codes, JSON
- [ ] FastAPI: routes, Pydantic, asynchronous endpoints
- [ ] Working with Databases from Python, external API integration
- [ ] Model Deployment: Docker

### 3. Mathematics → `03-math`
- [ ] Linear Algebra: vectors, matrices, eigenvalues, SVD
- [ ] Calculus: derivatives, gradient, chain rule
- [ ] Probability Theory: distributions, conditional probability, Bayes
- [ ] Statistics: estimators, confidence intervals, hypothesis testing

### 4. Classical ML → `04-classical-ml`
- [ ] Linear and Logistic Regression
- [ ] Evaluation Metrics (accuracy, precision/recall, ROC-AUC, MSE, etc.)
- [ ] Overfitting, Regularization, Bias-Variance
- [ ] Decision Trees, Random Forest
- [ ] Gradient Boosting
- [ ] Clustering, Dimensionality Reduction (PCA)
- [ ] Feature Engineering
- [ ] scikit-learn: pipelines, cross-validation
- [ ] Experiments and Tracking (MLflow or equivalent)

### 5. Deep Learning → `05-deep-learning`
- [ ] Perceptron, Backpropagation
- [ ] Optimizers (SGD, Adam)
- [ ] Regularization in Neural Networks (dropout, batch norm)
- [ ] PyTorch
- [ ] CNN
- [ ] RNN / LSTM
- [ ] Attention and Transformer

### 6. NLP and CV → `06-nlp-cv`
- [ ] Embeddings, Tokenization
- [ ] Text Classification
- [ ] Working with Images, Transfer Learning

### 7. LLMs and AI Agents → `07-llm-agents`
- [ ] How LLMs Work: tokens, context window, generation parameters (temperature, top-p)
- [ ] Working with LLMs via API: request format, streaming output, rate limits
- [ ] Prompt Engineering: instructions, few-shot, structured output (JSON)
- [ ] Embeddings and Vector Databases
- [ ] RAG (Retrieval-Augmented Generation): chunking, search, reranking, context assembly
- [ ] Tool Use / Function Calling and AI Agents: planning, "reasoning → action" loop
- [ ] LLM Frameworks: LangChain, LlamaIndex
- [ ] Evaluating LLM Systems: RAG quality metrics, debugging prompts and pipelines

### 8. Interview Preparation → `08-interview`
- [ ] Theoretical ML Questions
- [ ] Python and SQL Coding Problems
- [ ] Algorithms and Data Structures (basic level)
- [ ] ML Case Studies

## Practice
- [ ] First project: end-to-end on tabular data
- [ ] Second project: neural networks (NLP or CV)
- [ ] Third project: RAG assistant or AI agent with FastAPI and tests
- [ ] Set up repositories and resume

## Tags
Tags go in the chapter header: `tags: [theory, practice]`. Without `#`, hyphen-separated words.

**Content Type**
- `theory`: ideas, math, explanations
- `practice`: code, experiments, notebooks
- `interview`: interview questions and problems

**Cross-cutting Topics (added as needed)**
- `optimization`, `metrics`, `regularization`, `probability`, `evaluation`

## Notes
