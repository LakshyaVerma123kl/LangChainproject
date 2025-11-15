"""
AmbedkarGPT - A RAG-based Q&A System
This system uses LangChain, ChromaDB, and Ollama to answer questions
based on Dr. B.R. Ambedkar's speech content.
"""

import os
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate


def initialize_system():
    """
    Initialize the RAG system by loading documents, creating embeddings,
    and setting up the vector store.
    
    Returns:
        RetrievalQA: Configured QA chain ready to answer questions
    """
    print("🔄 Loading speech document...")
    
    # Step 1: Load the text file
    loader = TextLoader("speech.txt", encoding="utf-8")
    documents = loader.load()
    print(f"✅ Loaded document with {len(documents[0].page_content)} characters")
    
    # Step 2: Split text into manageable chunks
    print("🔄 Splitting text into chunks...")
    text_splitter = CharacterTextSplitter(
        chunk_size=200,  # Small chunks for better retrieval
        chunk_overlap=50,  # Overlap to maintain context
        separator="\n"
    )
    chunks = text_splitter.split_documents(documents)
    print(f"✅ Created {len(chunks)} text chunks")
    
    # Step 3: Create embeddings using HuggingFace
    print("🔄 Loading embedding model (this may take a moment)...")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    print("✅ Embedding model loaded")
    
    # Step 4: Create and persist vector store with ChromaDB
    # Step 4: Create and persist vector store with FAISS
    print("🔄 Creating vector store...")
    vectorstore = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )
    # Save to disk
    vectorstore.save_local("./faiss_index")
    print("✅ Vector store created and saved")    
    # Step 5: Initialize Ollama LLM
    print("🔄 Connecting to Ollama (Mistral 7B)...")
    llm = Ollama(
        model="mistral",
        temperature=0.3  # Lower temperature for more focused answers
    )
    print("✅ LLM initialized")
    
    # Step 6: Create custom prompt template
    prompt_template = """Use the following pieces of context to answer the question at the end. 
If you don't know the answer based on the context, just say that you don't know, don't try to make up an answer.
Keep your answer concise and directly based on the context provided.

Context: {context}

Question: {question}

Answer:"""
    
    PROMPT = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )
    
    # Step 7: Create RetrievalQA chain
    print("🔄 Setting up QA chain...")
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",  # Stuff all retrieved docs into prompt
        retriever=vectorstore.as_retriever(
            search_kwargs={"k": 3}  # Retrieve top 3 relevant chunks
        ),
        chain_type_kwargs={"prompt": PROMPT},
        return_source_documents=True  # Return source chunks for transparency
    )
    print("✅ QA chain ready!\n")
    
    return qa_chain


def ask_question(qa_chain, question):
    """
    Ask a question and get an answer from the RAG system.
    
    Args:
        qa_chain: The RetrievalQA chain
        question: User's question as a string
    
    Returns:
        dict: Contains answer and source documents
    """
    print(f"❓ Question: {question}")
    print("🔄 Retrieving relevant context and generating answer...\n")
    
    result = qa_chain.invoke({"query": question})
    
    print(f"💡 Answer: {result['result']}\n")
    
    # Display source chunks for transparency
    print("📚 Source Context Used:")
    for i, doc in enumerate(result['source_documents'], 1):
        print(f"\n[Chunk {i}]")
        print(doc.page_content[:150] + "..." if len(doc.page_content) > 150 else doc.page_content)
    
    print("\n" + "="*80 + "\n")
    return result


def main():
    """
    Main function to run the AmbedkarGPT Q&A system.
    """
    print("\n" + "="*80)
    print("🙏 Welcome to AmbedkarGPT - RAG-based Q&A System")
    print("="*80 + "\n")
    
    # Initialize the system
    qa_chain = initialize_system()
    
    # Example questions to demonstrate the system
    example_questions = [
        "What is the real remedy according to the text?",
        "What is the main problem with social reform?",
        "What must people do about the shastras?"
    ]
    
    print("📋 Running example questions:\n")
    for question in example_questions:
        ask_question(qa_chain, question)
    
    # Interactive mode
    print("\n💬 Interactive Mode - Ask your own questions!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    while True:
        user_question = input("Your question: ").strip()
        
        if user_question.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Thank you for using AmbedkarGPT!")
            break
        
        if not user_question:
            print("Please enter a valid question.\n")
            continue
        
        ask_question(qa_chain, user_question)


if __name__ == "__main__":
    main()