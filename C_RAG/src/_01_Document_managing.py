from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader, TextLoader, CSVLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List
from langchain_core.documents import Document
import re 

def Load_documents(file_path):
    Documents=PyPDFLoader(file_path)
    loaded_document=Documents.load()
    return loaded_document

def Recursive_chunks(documents : list[Document]):
    splitter=RecursiveCharacterTextSplitter(chunk_size=452, chunk_overlap=52)
    chunked_document=splitter.split_documents(documents)
    return chunked_document 

def Format_docs(Retrieved_docs):
    Context="\n\n".join(content.page_content for content in Retrieved_docs)
    return Context


def Decompose_sentences(text: str):
    text=re.sub(r"\s+"," ",text).strip() # (re.sub(pattern, replacement, text)  \s for whitespaces,+for one or more, if these pattern match, replace it with " ", on text, .strip() removes whitespaces from the text
    sentences=re.split(r"(?<=[.!?])\s+", text)
    return [s.strip() for s in sentences if len(s.strip()) > 20]


