import chromadb
import pypdf
import os
import pickle

# Global collection cache
_collection = None
_cache_file = "vectordb_cache.pkl"

def create_vector_db(pdf_path, collection_name, max_pages=None):
    """Create or load vector database from PDF"""
    global _collection
    
    # Return cached collection if exists
    if _collection is not None:
        return _collection
    
    try:
        if not os.path.exists(pdf_path):
            print(f"ERROR: File '{pdf_path}' not found!")
            return None
        
        print(f"Creating vector DB from {pdf_path}...")
        client = chromadb.Client()
        
        # Try to clear old collection if it exists
        try:
            client.delete_collection(name=collection_name)
        except:
            pass
        
        collection = client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )
        
        pypdf_reader = pypdf.PdfReader(pdf_path)
        total_pages = len(pypdf_reader.pages)
        
        # Limit pages for faster processing if specified
        pages_to_process = min(max_pages, total_pages) if max_pages else total_pages
        
        print(f"PDF loaded. Total pages: {total_pages}, Processing: {pages_to_process}")
        
        page_count = 0
        batch_size = 10  # Process in batches for efficiency
        batch_docs = []
        batch_ids = []
        
        for idx in range(pages_to_process):
            page = pypdf_reader.pages[idx]
            text = page.extract_text()
            
            if text.strip():
                batch_docs.append(text)
                batch_ids.append(f"page_{idx}")
                page_count += 1
                
                # Add batch to collection
                if len(batch_docs) >= batch_size:
                    print(f"Indexing pages {idx-batch_size+1} to {idx}...")
                    collection.add(documents=batch_docs, ids=batch_ids)
                    batch_docs = []
                    batch_ids = []
        
        # Add remaining pages
        if batch_docs:
            print(f"Indexing final batch...")
            collection.add(documents=batch_docs, ids=batch_ids)
        
        print(f"Vector DB created successfully! ({page_count} pages indexed)")
        _collection = collection
        return collection
    except Exception as e:
        print(f"ERROR in create_vector_db: {e}")
        import traceback
        traceback.print_exc()
        return None

def get_collection():
    """Get or create the collection"""
    if _collection is None:
        return create_vector_db("lnotes_book.pdf", "lnotes_collection", max_pages=500)
    return _collection
