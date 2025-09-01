import openai
import chromadb
from chromadb import Settings


#Read book summaries
def load_summaries(file_path):
    with open(file_path, 'r') as file:
        summaries = file.read()
    books = summaries.split('## Title: ')[1:]
    data = []
    for book in books:
        lines = book.strip().split('\n')
        title = lines[0]
        summary = ' '.join(lines[1:]).strip()
        data.append({'title': title, 'summary': summary})
    return data

# Generate embeddings
def get_embedding(text):
    response = openai.embeddings.create(
        input=text,
        model="text-embedding-3-small"
    )
    return response.data[0].embedding

# Store in ChromaDB
def store_in_chromadb(data):
    client = chromadb.Client(Settings())
    collection = client.create_collection("books")
    for idx, book in enumerate(data):
        embedding = get_embedding(book['summary'])
        collection.add(
            ids=[str(idx)],
            embeddings=[embedding],
            metadatas=[{'title': book['title']}],
            documents=[book['summary']]
        )
    return collection

def search_books(collection, query, top_k=3):
    embedding = get_embedding(query)
    results = collection.query(
        query_embeddings=[embedding],
        n_results=top_k
    )
    for i, doc in enumerate(results['documents'][0]):
        print(f"Result {i+1}:")
        print(f"Title: {results['metadatas'][0][i]['title']}")
        print("Summary:", doc)
        print("-" * 40)


if __name__ == "__main__":
    # Load book summaries
    data = load_summaries('book_summaries')

    # Store in ChromaDB
    collection = store_in_chromadb(data)

    # Example search
    query = "science fiction adventure"
    search_books(collection, query)