
def find_max_id(book_index):
    results = book_index.get(limit=1000)  
    
    print(results)
    print(results.keys())
    ids = [int(result["id"]) for result in results["metadatas"]]
    max_id = max(ids) if ids else None
    
    return max_id