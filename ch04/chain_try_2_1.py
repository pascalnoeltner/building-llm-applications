from utilities import to_obj
from chain_2_1 import web_searches_chain

#test chain invocation

assistant_instructions_str = {"assistant_type":
"Tour guide assistant",
"assistant_instructions": "You are a world-travelled"
                           "AI TOUR guide assistant",
"user question": "What can I do in the Spanish town of Astorga?"}


assistant_instructions_dict = to_obj(assistant_instructions_str)
web_searches_list = web_searches_chain.invoke(assistant_instructions_dict)

print(web_searches_list)