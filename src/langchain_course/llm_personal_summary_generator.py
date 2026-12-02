#feat: add personal summary generation using LangChain and Ollama


from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate #Imports the PromptTemplate class from LangChain.
from langchain_ollama import ChatOllama #Imports ChatOllama from the LangChain Ollama integration.It connects your LangChain application to Ollama. It allows you to send prompts to locally running chat models/

#load_dotenv()  #loads environment variables from a .env file into your Python environment.


def main():
    print("Hello from langchain-course!")

    information = """
    My Name is Sameer. I am working as a Software Developer at TCS.
    I have completed post graduate diploma in advanced computing.
    My skills include Python, FastAPI, LangChain, RAG and PostgreSQL.
    """

    summary_template = """
    Given the information {information} about me,
    write a summary about me in 50 words or less.
    """
  
    #It helps us create reusable prompts for an LLM. We can pass dynamic values using placeholders such as {information}.
    summary_prompt_template = PromptTemplate(
        input_variables=["information"], #This tells LangChain that the template expects an input variable named information
        template=summary_template  # provides the actual prompt instructions.
    )

  
    llm = ChatOllama(  #Connects LangChain to the Ollama service running on your machine.
        temperature=0,  # Temperature controls the randomness of the model's responses.
        model="gemma3:270m"  #Specifies which LLM you want to use
    )

    chain = summary_prompt_template | llm  # means first prepare the prompt, then send it to the LLM.

    response = chain.invoke(  #invoke() executes the complete chain.
        {"information": information}
    )

    print(response.content)


if __name__ == "__main__":  #It tells Python to execute the main() function only when the file is run directly
    main()
