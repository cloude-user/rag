import os
from langchain_community.document_loaders import DirectoryLoader, UnstructuredMarkdownLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_aws import BedrockEmbeddings
from langchain_community.vectorstores import Chroma
import boto3

def run_ingestion():
    # 1. Load Documents
    print("Loading documents...")
    loader = DirectoryLoader('./data/', glob="./**/*.md", loader_cls=UnstructuredMarkdownLoader)
    pdf_loader = DirectoryLoader('./data/', glob="./**/*.pdf", loader_cls=PyPDFLoader)
    
    docs = loader.load() + pdf_loader.load()

    # 2. Chunking Logic (Preserving technical context)
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True
    )
    splits = text_splitter.split_documents(docs)

    # 3. Setup AWS Bedrock Embeddings
    bedrock_client = boto3.client("bedrock-runtime")
    embeddings = BedrockEmbeddings(
        client=bedrock_client, 
        model_id="amazon.titan-embed-text-v2:0"
    )

    # 4. Create Local Vector Store
    print(f"Creating vector store in ./vector_db for {len(splits)} chunks...")
    vectorstore = Chroma.from_documents(
        documents=splits, 
        embedding=embeddings, 
        persist_directory="./vector_db"
    )
    print("Ingestion Complete!")

if __name__ == "__main__":
    run_ingestion()