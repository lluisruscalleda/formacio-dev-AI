# Step 4. Graph RAG architecture

## What is Graph RAG?

Graph RAG uses **entities** and **relationships** to retrieve connected knowledge from a knowledge graph. It can answer complex, **multi-hop questions** by exploring relationships between entities.

## Graph RAG architecture

### Build flow (create the knowledge graph)

```mermaid
flowchart LR
  DOC[Documents] --> EXT[Entity and relationship extraction]
  EXT --> KG[Knowledge graph]
```

Example relationships in the graph:

- **Person** —(WORKS_AT)—> **Company**
- **Person** —(OWNS)—> **Project**
- **Company** —(USES)—> **Product**
- **Project** —(USES)—> **Product**

### Query flow (answer questions using the graph)

```mermaid
flowchart LR
  UQ[User query] --> EL[Entity linking]
  EL --> GT[Graph traversal /\ncommunity search]
  GT --> RF[Related facts +\nsupporting chunks]
  VS[(Optional vector store\nrelevant text chunks)] -.-> RF
  RF --> CB[Context builder\nCombine graph facts and text]
  CB --> LLM[LLM]
  LLM --> AN[Grounded answer with\nsources / paths]
```

**Entity linking:** Identify entities in the query that exist in the graph.

**Graph traversal / community search:** Find connected entities; explore neighbourhoods (multi-hop).

**Context builder:** Combine graph facts and text chunks into a prompt.

## Local search vs global search

| Mode | Focus | Best for |
|------|--------|----------|
| **Local search** | Detailed facts around **specific entities** and immediate neighbours | Precise, **entity-centric** information |
| **Global search** | Whole graph: higher-level patterns, summaries, themes across many entities | Broad questions needing an overall view of the domain |

## Best for

- Research and literature analysis
- Fraud analysis (linking people, companies, transactions)
- Organisational knowledge and enterprise data
- Relationship-heavy data (people, products, projects, etc.)

## Strengths

- **Explainable connections** through graph paths
- **Multi-hop reasoning** across related entities
- Combines structured graph knowledge with unstructured text from documents

## Limitations

- Graph **construction cost** (entity and relation extraction can be complex and expensive)
- Entity resolution (matching the same entity across documents) and ongoing **maintenance**

## Key takeaway

Graph RAG retrieves **relationships**, not only similar text.

---

[← Previous](03-hybrid-rag-architecture.md) | [Index](index.md) | [Next →](05-agentic-rag-architecture.md)
