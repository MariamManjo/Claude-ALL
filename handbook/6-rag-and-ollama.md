# 6 · RAG and Ollama

## RAG: answer from your files

A closed-book exam: the model answers from memory, and sometimes invents.
An open-book exam: first it finds the page, then it answers. That is RAG.

```mermaid
flowchart LR
    F[Your files] --> C[Cut into facts] --> S[(Search)]
    Q[Question] --> S --> B[3 best facts] --> M[Model] --> A[Answer + fact number]
```

| | Way | When |
|---|---|---|
| 1 | Paste the facts in the prompt | Up to a few pages |
| 2 | A **Project** in Claude | Your own documents, no code |
| 3 | [04_rag.py](../python/04_rag.py) | You want to see how it works |
| 4 | Embeddings + a vector database (Chroma, pgvector) | Many documents, search by meaning |

**Wrong answer? Look at the found facts first.** If the right fact is not there, the problem is the search, not the model.

## Ollama: a model on your own computer

**Good:** free, private, works without internet.
**Not so good:** slower, and weaker than Claude. It needs memory and disk space.

1. Install it: [ollama.com/download](https://ollama.com/download)
2. Get a model. Look at its **size** first: [ollama.com/library](https://ollama.com/library). Many are bigger than 5 GB

   ```bash
   ollama run qwen3.5
   ```

3. Use it with our Python agents: write `MODEL=ollama` in `python/.env`

**With Claude Code:** `ollama launch claude`. Ollama says: set the context to **64k or more**, or it forgets the start of the work. ([guide](https://docs.ollama.com/integrations/claude-code))

## Which brain?

| | Price | Private? | Card? |
|---|---|---|---|
| **Your Claude plan** | You already pay | [Your settings](https://claude.ai/settings) | Already there |
| **Claude API** | You pay for tokens | Yes, for business use | Yes |
| **Gemini API, free** | 0, with limits | No: Google uses it to improve its products | The free tier needs no billing. 18+ |
| **Ollama** | 0 | Yes, it stays on your computer | No |
