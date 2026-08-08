import chromadb
from sentence_transformers import SentenceTransformer
from groq import Groq
from dotenv import load_dotenv
from tavily import TavilyClient
import os


load_dotenv()


groq_client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)
tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

client = chromadb.PersistentClient(path="chroma_db")


collection = client.get_collection(
    name="documents"
)


model = SentenceTransformer("all-MiniLM-L6-v2")
def check_context_sufficiency(query, context):

    prompt = f"""
You are checking whether the retrieved documents
contain enough information to answer the user's question.

Question:
{query}

Retrieved context:
{context}

Can the question be answered accurately using ONLY
the retrieved context?

Reply with ONLY one word:

YES

or

NO
"""

    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()
def search_web(query): 
    response = tavily_client.search( query=query, max_results=5 ) 
    return response
def create_web_context(search_results): 
    web_context = "" 
    for result in search_results["results"]: 
        web_context += f""" 
        Title: {result["title"]} 
        URL: {result["url"]} 
        Content: {result["content"]} 
        ------------------------- """ 
        return web_context
query = input("Enter your question: ")


query_embedding = model.encode(query)


results = collection.query(
    query_embeddings=[query_embedding.tolist()],
    n_results=3
)

context = ""

for chunk in results["documents"][0]:
    context += chunk + "\n\n"
sufficient = check_context_sufficiency(
    query,
    context
)

print("\nContext sufficient:", sufficient)
if sufficient == "YES":

    print("\nEnough information was found.")

    prompt = f"""
Answer the question using ONLY the given context.

Do not make up information.

Context:
{context}

Question:
{query}
"""

    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    print("\nAnswer:")
    print(response.choices[0].message.content)
else:
    print("\nThe documents do not contain enough information.")

    permission = input(
        "\nWould you like me to search the web? (yes/no): "
    )

    if permission.lower() == "yes":

         print("\nWeb search approved.")
         search_results = search_web(query) 
         web_context = create_web_context( 
             search_results )
         prompt = f""" 
         Answer the user's question using the web search results. 
         Question: {query} 
         Web search results: {web_context} 
         Give an accurate answer based on the search results. 
         Do not make up information. """ 
         response = groq_client.chat.completions.create( 
             model="llama-3.3-70b-versatile", 
             messages=[ 
                 {
                      "role": "user", 
                      "content": prompt 
                } 
            ], 
            temperature=0 )
         print("\nAnswer:") 
         print(response.choices[0].message.content)
    else:
        print("\nOkay. I will not search the web.")