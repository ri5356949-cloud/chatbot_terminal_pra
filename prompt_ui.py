from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate
load_dotenv()
model = ChatOpenAI()

st.header('Research Tool')

paper_input = st.selectbox("select research paper name",["select...","Attention is all you need","Beart:pretraning of deep transformer","gpt-3 languag models are free shot learners","diffusion models beat genai image synthesis"])
style_input = st.selectbox("select explanation style ",["beginner-friendly","technical","code-oriented","mathimatical"])
length_input = st.selectbox("select explanation length",["short (1-2 paragraph)","medium(3-5 paragraph)","large(5-6 paragraph)"])

template = PromptTemplate(
    template="""
please sumarize the search paper titled "{paper_input}" with the following specifications:
explanation style : {style_input}
explanation length : {length_input}
1. mathimatical details :
relevent mathimatical equation in the papers.
2.Analogies:
  -use relatble analogis simpltfy to complex idea.
  if ceartain information is not valid in the paper.
  ensure the summary is clear, accurate, and aligent with the provided style and length
""",
input_variables=['paper_input','style_input','length_input']

)
# fill the place holder
prompt=template.invoke({
    'paper_input':paper_input,
    'style_input':style_input,
    'length_input':length_input
})


if st.button('summarize'):
    result= model.invoke(prompt)
    st.write(result.content)