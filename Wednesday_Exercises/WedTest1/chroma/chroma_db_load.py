import chromadb


def load_chroma():
    
    client = chromadb.Client()
    book_index = client.create_collection(name = "books")
    with open("/Users/giuliomartini/Desktop/CODING_EXERCISE/books.json") as file:
            books_from_json_pre_read = file.read()
            books_from_json = json.loads(books_from_json_pre_read)

        for index, book in enumerate(books_from_json):
            counters = []
            book_index.add(
                documents = book["title"],
                metadatas = [{
                    "author" : book["author"],
                    "country" : book["country"],
                    "language" : book["language"],
                    "year" : book["year"],
                    "image" : book["imageLink"]
                }],
                ids = [str(index)]
            )
    return client, book_index