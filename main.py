
import streamlit as st
import os
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_community.llms import HuggingFacePipeline
from transformers import pipeline

@st.cache_resource 
def load_llm():
    pipe = pipeline("text-generation", model="gpt2",  device=-1)
       
    return HuggingFacePipeline(pipeline=pipe)

with st.sidebar:
    st.header('About')
    st.markdown(
        """
        This app is a FREE PDF chatbot
        - Streamlit
        - HuggingFace Embeddings
        - LangChain
        """
    )
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    st.write('Made by Samyak')
    
def main():
    st.header("DocuChat 📖")
    st.header("📄 Explore the PDF")
    pdf = st.file_uploader("Upload your PDF", type="pdf")

    if pdf is not None:
        st.write(pdf.name)

        # Read PDF
        read_pdf = PdfReader(pdf)
        document = ""

        for page in read_pdf.pages:
            if page.extract_text():
                document += page.extract_text()

        # Split text
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=100
        )
        chunks = text_splitter.split_text(document)

        file_name = pdf.name[:-4]

        @st.cache_resource
        def load_embeddings():
            return HuggingFaceEmbeddings(
                model_name="all-MiniLM-L6-v2"
            )
        embeddings = load_embeddings()
        # Load or Create FAISS
        
        if os.path.exists(file_name):
            st.write("Loading existing vector store...")
            VectorStore = FAISS.load_local(
                file_name,
                embeddings,
                allow_dangerous_deserialization=True
            )
        else:
            st.write("Creating new vector store...")
            VectorStore = FAISS.from_texts(chunks, embedding=embeddings)
            VectorStore.save_local(file_name)

        st.success("✅ File processed successfully!")

        # Load LLM + Chain
        llm = load_llm()
        prompt_template = """
        Answer the question based only on the context below.

        Context:
        {context}

        """

        prompt = PromptTemplate(
            input_variables=["context", "question"],
            template=prompt_template
        )

        chain = prompt | llm

        # User Question
        with st.form("qa_form"):
            user_query = st.text_input("💬 Ask a question from the PDF")
            submit = st.form_submit_button("Ask")

        if submit and user_query:
            docs = VectorStore.similarity_search(user_query, k=3)

            context = "\n".join([doc.page_content for doc in docs])

            with st.spinner(" Thinking..."):
                response = chain.invoke({
                "context": context,
                "question": user_query
            })

            st.subheader("Answer:")
            st.write(response)

if __name__ == "__main__":
    main()

