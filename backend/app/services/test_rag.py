from rag_service import answer_question

question = input("Ask your question: ")

answer = answer_question(question)

print("\nAnswer:")
print(answer)