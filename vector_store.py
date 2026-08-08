import chromadb

from embeddings import generate_embeddings

all_chunks, embeddings = generate_embeddings()

client = chromadb.PersistentClient(path="chroma_db")

collection = client.create_collection(
    name="documents"
)

for i in range(len(all_chunks)):

    collection.add(

        ids=[str(i)],

        embeddings=[embeddings[i]],

        documents=[all_chunks[i]["text"]],

        metadatas=[
            {
                "document": all_chunks[i]["document"]
            }
        ]

    )

print("Vector Database Created Successfully!")
