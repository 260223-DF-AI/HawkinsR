import os
from dotenv import load_dotenv
load_dotenv()

from agents.retriever import retriever_node

state = {
    "question": "When was Artemis scheduled to launch?",
    "plan": ["When was Artemis scheduled to launch?"],
    "current_subtask_index": 0,
}
out = retriever_node(state)

print("Got", len(out["retrieved_chunks"]), "chunks")
for c in out["retrieved_chunks"]:
    print(f"  [{c['relevance_score']:.3f}] {c['source']}#p{c['page_number']}: "
          f"{c['content'][:80]}...")