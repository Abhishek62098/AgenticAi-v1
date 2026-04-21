from langchain_ollama import OllamaLLM

def generate_answer(question: str, context: str) -> str:
    """Generate answer using Ollama LLM"""
    try:
        # Try to use Ollama with llama2
        try:
            llm = OllamaLLM(model="mistral", temperature=0.7)
            
            prompt = f"""Based on the following context, answer the question concisely.

Context:
{context}

Question: {question}

Answer:"""
            
            response = llm.invoke(prompt)
            return response.strip()
        except Exception as ollama_error:
            # Fallback: If Ollama is not available, use context-based answer
            print(f"Note: Ollama not available ({str(ollama_error)}), using context-based response")
            
            # Simple fallback - return relevant context as answer
            if context:
                return f"Based on the document:\n\n{context[:500]}..."
            else:
                return "I couldn't find relevant information to answer your question."
                
    except Exception as e:
        return f"Error generating answer: {str(e)}"
