try:
    from backend.core.retrieval import search_index
    from backend.core.prompt_builder import build_prompt
    from backend.core.llm import groq_chat
except ImportError:
    from core.retrieval import search_index
    from core.prompt_builder import build_prompt
    from core.llm import groq_chat

def answer_query(query, mode="default"):
    # Step 1 — semantic search
    top_chunks = search_index(query, top_k=5)

    # Step 2 — build LLM prompt
    messages = build_prompt(query, top_chunks, mode=mode)

    # Step 3 — generate completion
    answer = groq_chat(messages)

    return {
        "answer": answer,
        "sources": top_chunks
    }
