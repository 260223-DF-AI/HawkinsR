import os
from dotenv import load_dotenv
load_dotenv()

from agents.supervisor import build_supervisor_graph

graph = build_supervisor_graph()
config = {"configurable": {"thread_id": "demo-1"}}

result = graph.invoke(
    {"question": "What caused the delays to the Artemis II launch?", "user_id": "Rich"},
    config=config,
)
print("FINAL ANSWER:")
print(result["analysis"]["answer"])
print("\nCONFIDENCE:", result["confidence_score"])
print("\nSCRATCHPAD:")
for line in result["scratchpad"]:
    print(" ", line)


# graph.update_state(config, {"needs_hitl": False, "confidence_score": 1.0})
# final = graph.invoke(None, config=config)