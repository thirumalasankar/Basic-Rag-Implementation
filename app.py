import os
from dotenv import load_dotenv

# Updated Imports (NEW STRUCTURE)
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI


# ----------------------------
# 1. Load Environment Variables
# ----------------------------
load_dotenv()
#api_key = os.getenv("JFuFAL1_gPgPPMuoeood1BMjqewIzVxGOqdiZ4M3cZjmOooCdNE_KOexjhiLscoqowWGHtZGxvT3BlbkFJd0lFAze2nbNnT61JRB5QBb4O00u8vkcl-N-5nIB9qpIikucXw_VTyo3XXVcNilZPyl3gyrrNQA")
api_key = os.getenv("OPENAI_API_KEY")


if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")


# ----------------------------
# 2. Load Document
# ----------------------------
def load_document(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


# ----------------------------
# 3. Split into Chunks
# ----------------------------
def split_text(text):
    splitter = CharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )
    return splitter.split_text(text)


# ----------------------------
# 4. Create Vector Store
# ----------------------------
def create_vector_store(chunks):
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_texts(chunks, embeddings)
    return vectorstore


# ----------------------------
# 5. Retrieve Relevant Chunks
# ----------------------------
def retrieve_documents(vectorstore, query, k=3):
    docs = vectorstore.similarity_search(query, k=k)
    return docs


# ----------------------------
# 6. Generate Final Answer
# ----------------------------
def generate_answer(context, query):
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

    prompt = f"""
You are a helpful AI assistant.
Use ONLY the provided context to answer.
If the answer is not in context, say "I don't know."

Context:
{context}

Question:
{query}

Answer:
"""

    response = llm.predict(prompt)
    return response


# ----------------------------
# MAIN EXECUTION FLOW
# ----------------------------
def main():
    print("Loading document...")
    text = load_document("documents.txt")

    print("Splitting into chunks...")
    chunks = split_text(text)

    print(f"Total chunks created: {len(chunks)}")

    print("Creating vector store...")
    vectorstore = create_vector_store(chunks)

    while True:
        query = input("\nAsk a question (or type 'exit'): ")

        if query.lower() == "exit":
            break

        print("Retrieving relevant documents...")
        docs = retrieve_documents(vectorstore, query)

        context = "\n".join([doc.page_content for doc in docs])

        print("Generating answer...")
        answer = generate_answer(context, query)

        print("\n📌 Answer:")
        print(answer)


if __name__ == "__main__":
    main()