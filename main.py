import os
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain.llms import HuggingFacePipeline
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline
from langchain.utilities import SerpAPIWrapper
import PyPDF2
def load_txt_docs(folder="data"):
    docs = []
    for file in os.listdir(folder):
        if file.endswith(".txt"):
            with open(os.path.join(folder, file), "r", encoding="utf-8") as f:
                docs.append(f.read())
    return docs

documents = load_txt_docs()
documents += [
    "RAG stands for Retrieval-Augmented Generation...",
    "It combines a retriever and a language model..."
]

embedding_model = "sentence-transformers/all-MiniLM-L6-v2"
embeddings = HuggingFaceEmbeddings(model_name=embedding_model)
vectorstore = FAISS.from_texts(documents, embeddings)

model_name = "google/flan-t5-small"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
llm_pipe = pipeline("text2text-generation", model=model, tokenizer=tokenizer)
llm = HuggingFacePipeline(pipeline=llm_pipe)


retriever = vectorstore.as_retriever(search_kwargs={"k": 2})
qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)


serpapi_api_key = "d5c3965055f198f37de89d14ad337a5f17867d77a6a3aa61a358e93d9b5bf46f"
search = SerpAPIWrapper(serpapi_api_key=serpapi_api_key)

def ask_bot(query):
  
    answer = qa_chain.run(query)
    if len(answer.strip()) < 10:  
        answer = search.run(query)
        return f"Web Answer: {answer}"
    else:
        return f"Local Answer: {answer}"


print("RAG Smart Knowledge Assistant")
print("Type 'exit' to quit\n")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    response = ask_bot(user_input)
    print("Bot:", response)



import gradio as gr
gr.Interface(fn=ask_bot, inputs="text", outputs="text",
             title="RAG Smart Knowledge Assistant",
             description="Ask anything! Answers come from your documents or web.").launch()


