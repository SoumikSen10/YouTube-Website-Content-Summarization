import validators
import streamlit as st

from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import (
    YoutubeLoader,
    UnstructuredURLLoader
)

## Streamlit App
st.set_page_config(page_title = "LangChain : Summarize Text from YT or website", page_icon = "🌐", layout = "wide")

st.title("🌐 Langchain : YouTube and Website Content Summarization")

st.subheader("Summarize URL")


# Get the Groq API Key and url(YT or website) to be summarized
with st.sidebar :
    groq_api_key = st.text_input("Groq API Key", value = "", type = "password")
    
generic_url = st.text_input("URL", label_visibility = "collapsed")   

# -------- STOP APP ON FIRST LOAD --------
if not groq_api_key.strip():
    st.info("🔑 Please enter your Groq API key to get started.")
    st.stop()
 

# Initialize the LLM
llm = ChatGroq(model = "llama-3.1-8b-instant", groq_api_key = groq_api_key)

# Prompt Template for Summarization
prompt_template = """
Provide a summary of the following content in 300 words.

Content : {text}
"""

prompt = PromptTemplate(
    input_variable = ["text"],
    template = prompt_template
)

# Runnable Stuff Chain
chain = prompt | llm | StrOutputParser()

if st.button("Summarize the Content from YT or Website") :
    # Validate all the inputs
    if not groq_api_key.strip() or not generic_url.strip() :
        st.error("Please provide the information to get started")
        
    elif not validators.url(generic_url) :
         st.error("Please enter a valid URL. It can be either a YT video url or a website url")
         
    else :
         try :
            with st.spinner("Summarizing the Content...") :
                
                # Loading the website or yt video data
                if "youtube.com" in generic_url :
                    loader = YoutubeLoader.from_youtube_url(generic_url, 
                     add_video_info = False)
                else :
                    loader = UnstructuredURLLoader(
                     urls = [generic_url], 
                     ssl_verify = False, 
                     headers = {"User-Agent" : "Mozilla/5.0 (Macintosh; Intel Mac OS X 13_5_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36"})    
                
                documents = loader.load()  
                
                # Stuff strategy → combine text
                full_text = "\n\n".join(
                    doc.page_content for doc in documents
                )

                # Run chain for summarization
                output_summary = chain.invoke(
                    {"text": full_text}
                )
                
                st.success(output_summary)
                  
         except Exception as e :
             st.exception(e)
                       