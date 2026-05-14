import streamlit as st
import boto3
from langchain_aws import ChatBedrock, BedrockEmbeddings
from langchain_chroma import Chroma
from langchain_classic.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate

# 1. AWS Session
# This will use your IAM role or local credentials
session = boto3.Session(region_name="us-east-1") 
bedrock_client = session.client("bedrock-runtime")

embeddings = BedrockEmbeddings(
    client=bedrock_client, 
    model_id="amazon.titan-embed-text-v2:0"
)
vectorstore = Chroma(
    persist_directory="./vector_db", 
    embedding_function=embeddings
)

# This model bypasses Marketplace issues as it is first-party AWS.
llm = ChatBedrock(
    model_id="amazon.nova-micro-v1:0",
    client=bedrock_client,
    model_kwargs={"temperature": 0} 
)

# 4. Strict Technical Prompt
template = """You are the Project Nova Architect. 
Answer using ONLY the context provided. If you don't know, say you don't know.
Context: {context}
Question: {question}
Answer:"""
QA_PROMPT = PromptTemplate(template=template, input_variables=["context", "question"])

st.title("🚀 Project Nova: AWS Native Brain")

query = st.chat_input("Ask about Architecture or DevOps...")
if query:
    with st.spinner("Processing with Amazon Nova..."):
        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            retriever=vectorstore.as_retriever(search_kwargs={"k": 5}),
            chain_type_kwargs={"prompt": QA_PROMPT}
        )
        response = qa_chain.invoke({"query": query})
        st.write(response["result"])