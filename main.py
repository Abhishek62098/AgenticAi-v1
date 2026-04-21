from graph import graph
from state import State
from vectorDb import create_vector_db

def main():
    """Main chat loop"""
    print("="*60)
    print("RAG Chatbot - Ask questions about lnotes_book.pdf or the web")
    print("="*60)
    
    # Initialize vector DB
    print("\nInitializing vector database...")
    collection = create_vector_db("lnotes_book.pdf", "lnotes_collection")
    
    if not collection:
        print("Failed to initialize vector database. Check if PDF exists.")
        return
    
    print("Vector database ready!\n")
    
    # Chat loop
    while True:
        try:
            question = input("You: ").strip()
            
            if not question:
                continue
            
            if question.lower() in ["exit", "quit", "bye"]:
                print("Goodbye!")
                break
            
            # Create initial state
            initial_state = {
                "question": question,
                "messages": [{"role": "user", "content": question}],
                "context": "",
                "answer": "",
                "current_step": ""
            }
            
            # Run the graph
            print("\nProcessing...\n")
            result = graph.invoke(initial_state)
            
            answer = result.get("answer", "No answer generated")
            print(f"Assistant: {answer}\n")
            
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {str(e)}\n")

if __name__ == "__main__":
    main()
