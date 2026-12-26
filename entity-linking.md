# Entity Linking

## Introduction

## ICD10-CM

### Approach: Prompting with a Language Model (MedGemma, Claude, Claude + MCP tools)

[Medium Post](https://medium.com/@gabi.preda/extracting-icd-10-codes-from-clinical-notes-using-medgemma-61133bf0d170)


### Approach: Prompt Optimization with DSPy and GEPA


### Approach: Develop Pytorch Model for ICD10-CM Entity Linking


### Approach 3: RAG with Knowledge Graphs

#### Creating a Knowledge Graph

- Create a knowledge graph using the ICD10-CM code system
- Generate vector embeddings for each code
- Deploy the knowledge graph to a cloud platform


### Approach 4: Information Retrieval with Semantic Search and Re-Ranking

[Blog Post](https://weaviate.io/blog/late-interaction-overview)

- Fine-tune embeddings and re-ranker models on ICD10-CM data
- Use Optuna for hyperparameter optimization
- Evaluate the performance of the semantic search and re-ranking system