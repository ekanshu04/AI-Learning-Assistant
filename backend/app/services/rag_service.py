from embedding_service import get_embedding
from vector_store import search
from ai_service import generate_response


def answer_question(question):

    # Convert question into embedding
    question_embedding = get_embedding(question)

    # Search FAISS for relevant chunks
    results = search(question_embedding)

    # Combine the relevant chunks
    context = "\n\n".join(results)

    # Generate answer using Groq
    answer = generate_response(context, question)

    return answer