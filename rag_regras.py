import os
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env (como a GROQ_API_KEY)
load_dotenv()

# Imports do LangChain
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_groq import ChatGroq
from langchain_classic.chains import RetrievalQA

