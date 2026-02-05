from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

from langchain_core.runnables import RunnablePassthrough, RunnableParallel
from operator import itemgetter
from langchain_core.output_parsers import StrOutputParser

model = OllamaLLM(model="llama3.2")

template = """
You are an expert in answering questions about a pizza restaurant

Here are some relevant reviews : {reviews}

Here is the question to answer: {question}
"""
prompt = ChatPromptTemplate.from_template(template)


chain = prompt | model #original simple
#1. 
# setup_and_retrieval = RunnableParallel({"question": RunnablePassthrough(), "reviews": itemgetter("question") | retriever })
# output_parser = StrOutputParser()
# naive_retrieval_chain = setup_and_retrieval | prompt | model | output_parser

#2.
# setup_and_retrieval2 = RunnableParallel({"question": itemgetter("question") |  RunnablePassthrough(), "reviews": itemgetter("question") |  retriever })
# naive_retrieval_chain2 = setup_and_retrieval2 | prompt | model | output_parser

#3.
# setup_and_retrieval3 = RunnableParallel({"question": itemgetter("question") |  RunnablePassthrough(), "reviews": itemgetter("question") | retriever }) | RunnablePassthrough.assign(reviews=itemgetter("reviews"))
# naive_retrieval_chain3 = setup_and_retrieval3 | prompt | model | output_parser

while True:
    print("\n\n----------------------------")
    question = input("Ask your question (q to quit); ")
    print("\n\n")
    if question=='q':
        break
    reviews=retriever.invoke(question)
    result = chain.invoke({"reviews": reviews, "question": question})
    
    #for result1, retriever is in the setup and retriever already
    # result1 = naive_retrieval_chain.invoke({"question": question})
    
    #2,3 
    # result3 = naive_retrieval_chain3.invoke({"question": question})
    
    
    
    print(result)
    print("==========================")
    # print(result1)
    print("==========================")
    # print(result3)
    print("==========================")
    

