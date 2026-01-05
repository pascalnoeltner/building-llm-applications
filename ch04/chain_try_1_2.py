from chain_1_2 import assistant_instructions_chain

question = 'What can I see and do in the German town of Heidelberg?'

assistant_instructions_dict = assistant_instructions_chain.invoke(question)

print(assistant_instructions_dict)