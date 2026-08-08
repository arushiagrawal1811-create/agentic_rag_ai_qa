
import streamlit as st
import chromadb
from sentence_transformers import SentenceTransformer
from groq import Groq
from dotenv import load_dotenv
from tavily import TavilyClient
import os
st.set_page_config(
    page_title="Document Q&A",
    page_icon="📚"
)
load_dotenv()
groq_client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)
tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)
client = chromadb.PersistentClient(
    path="chroma_db"
)
collection = client.get_collection(
    name="documents"
)
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)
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

Reply with ONLY YES or NO.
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

    return response.choices[0].message.content.strip().upper()




def search_web(query):

    return tavily_client.search(
        query=query,
        max_results=5
    )




def create_web_context(search_results):

    web_context = ""

    for result in search_results["results"]:

        web_context += f"""
Title: {result["title"]}

URL: {result["url"]}

Content:
{result["content"]}

-------------------------
"""

    return web_context




st.title("📚 Document Q&A System")

st.write(
    "Ask questions about the documents in your knowledge base."
)


query = st.text_input(
    "Enter your question:"
)



if st.button("Ask Question"):

    if not query.strip():

        st.warning("Please enter a question.")

    else:

        with st.spinner("Searching your documents..."):

            
            query_embedding = model.encode(query)

            
            results = collection.query(
                query_embeddings=[query_embedding.tolist()],
                n_results=3
            )


        if not results["documents"] or not results["documents"][0]:

            st.error("No documents were found in the database.")

        else:

            
            documents = results["documents"][0]

          
            context = ""

            for chunk in documents:

                context += chunk + "\n\n"


           

            with st.spinner("Checking the retrieved information..."):

                sufficient = check_context_sufficiency(
                    query,
                    context
                )


            

            if sufficient == "YES":

                prompt = f"""
Answer the question using ONLY the context below.

Do not make up information.

Context:
{context}

Question:
{query}
"""

                with st.spinner("Generating answer..."):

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

                answer = response.choices[0].message.content

                st.success("Answer found in your documents.")

                st.subheader("Answer")

                st.write(answer)


           

            else:

                st.warning(
                    "The documents do not contain enough information "
                    "to answer this question."
                )

                st.session_state["web_query"] = query



if "web_query" in st.session_state:

    st.write("Would you like me to search the web?")

    col1, col2 = st.columns(2)


    with col1:

        if st.button("Yes, search the web"):

            web_query = st.session_state["web_query"]

            with st.spinner("Searching the web..."):

                search_results = search_web(web_query)

                web_context = create_web_context(
                    search_results
                )



            prompt = f"""
Answer the user's question using the web search results.

Question:
{web_query}

Web search results:
{web_context}

Give an accurate answer based on the search results.

Do not make up information.
"""

            with st.spinner("Generating answer..."):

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

            answer = response.choices[0].message.content

            st.success("Answer generated using web search.")

            st.subheader("Answer")

            st.write(answer)

            # Remove stored query
            del st.session_state["web_query"]



    with col2:

        if st.button("No, don't search"):

            st.info(
                "Okay. I will not search the web."
            )

            del st.session_state["web_query"]

