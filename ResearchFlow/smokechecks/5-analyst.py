import os
from dotenv import load_dotenv
load_dotenv()

from agents.retriever import retriever_node
from agents.analyst import analyst_node

state = {
    "question": "When did Artemis II launch?",
    "plan": ["When did Artemis II launch?"],
    "current_subtask_index": 0,
}
state.update(retriever_node(state))
state.update(analyst_node(state))
import json
print(json.dumps(state["analysis"], indent=2))
print("Confidence:", state["confidence_score"])