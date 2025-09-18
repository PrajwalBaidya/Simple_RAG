import streamlit as st
import os
os.environ["HF_HUB_DISABLE_SSL_VERIFICATION"] = "1"
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import HuggingFacePipeline
from langchain.chains import RetrievalQA

from transformers import pipeline
import torch
import tempfile
import pandas as pd 
#import os

st.set_page_config(page_title="📄 Document Q&A", layout="centered")
st.title("📄 Document Q&A with Hugging Face + LangChain")

# Upload file
uploaded_file = st.file_uploader("Upload a .txt or .csv file or .xlsx file", type=["txt", "csv","xlsx"])

# Input query
query = st.text_input("Ask a question based on the document")

if uploaded_file and query:
    with st.spinner("Processing the document..."):
        # Save uploaded file to a temp path
        with tempfile.NamedTemporaryFile(delete=False,suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp_file:
            tmp_file.write(uploaded_file.read())
            orig_file_path = tmp_file.name
        
        temp_txt_file_path = None  # Initialize variable to hold the path of the temporary text file

        # Load document
        if uploaded_file.name.endswith('.xlsx'):
            # Read Excel and convert to text
            df = pd.read_excel(orig_file_path)
            #text = "\n".join(df.astype(str).agg(' '.join, axis=1).tolist())
            text = df.astype(str).apply(lambda x: ' '.join(x), axis=1).str.cat(sep='\n' )
            #Save text to a tem .txt file for TextLoader
            with tempfile.NamedTemporaryFile(delete=False,suffix=".txt",mode="w",encoding = "utf-8") as txt_file:
                txt_file.write(text)
                temp_txt_file_path = txt_file.name
           # with open(file_path + ".txt", "w", encoding="utf-8") as f:
            #    f.write(text)
            #file_path = file_path + ".txt"
            loader = TextLoader(temp_txt_file_path, encoding="utf-8")
            docs = loader.load()
            #os.remove(file_path)  # Remove the intermediate text file

        else: 
            loader = TextLoader(orig_file_path, encoding="utf-8")
            docs = loader.load()
            # Split into chunks
        splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=50)
        split_docs = splitter.split_documents(docs)

        # Embedding model
        embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

        # Vector DB
        db = FAISS.from_documents(split_docs, embedding)
        retriever = db.as_retriever()

        # Hugging Face LLM (Falcon-7B or GPT2)
        #model_name = "tiiuae/falcon-7b-instruct"
        model_name = "gpt2"
        device = 0 if torch.cuda.is_available() else -1 
        # try:
        hf_pipeline = pipeline(
            "text-generation",
            model=model_name,
            max_new_tokens=256
        )
        # except Exception as e:
        #     st.warning(f"Falcon-7B model too large or failed: {e}. Falling back to GPT2.")
        #     hf_pipeline = pipeline(
        #         "text-generation",
        #         model="gpt2",
        #         max_new_tokens=256,
        #         device=-1
        #     )

        llm = HuggingFacePipeline(pipeline=hf_pipeline)

        # Retrieval Q&A
        qa = RetrievalQA.from_chain_type(
            llm=llm,
            retriever=retriever,
            return_source_documents=False
        )

        result = qa({"query": query})

        # Output
        st.subheader("🧠 Answer")
        st.success(result["result"])
    #    st.write("Retrieved context:", result["source_documents"])

        # Cleanup
        if temp_txt_file_path:
            os.remove(temp_txt_file_path)
        os.remove(orig_file_path)