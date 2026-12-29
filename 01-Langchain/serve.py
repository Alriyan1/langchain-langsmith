from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langserve import add_routes
import os
from dotenv import load_dotenv
load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

model = ChatOpenAI(model="gpt-4o", temperature=0)

system_template = (
    "Translate only the user's message into {language}. "
    "Output only the translation."
)

prompt_template = ChatPromptTemplate.from_messages(
    [
        ('system',system_template),
        ('user','{text}')
    ]
)

parser = StrOutputParser()

chain = prompt_template|model|parser

app = FastAPI(
    title="Langchain serve",
    version="1.0",
    description="A simple API server using Langchain runnable interfaces"
)

add_routes(
    app,
    chain,
    path='/chain'
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app,host="localhost",port=8000)