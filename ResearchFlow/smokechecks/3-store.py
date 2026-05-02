from memory.store import (
    save_user_preferences,
    get_user_preferences,
    append_query,
    get_query_history
)

save_user_preferences("alice", {"verbosity": "verbose", "trusted_sources": ["nytimes.com"]})
print(get_user_preferences("alice"))
# → {'verbosity': 'verbose', 'trusted_sources': ['nytimes.com']}

append_query("alice", "What is the GDP of France?")
append_query("alice", "What is the population of France?")
print(get_query_history("alice"))
# → ['What is the GDP of France?', 'What is the population of France?']

print(get_user_preferences("bob"))
# → defaults