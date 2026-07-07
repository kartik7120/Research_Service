from langgraph.graph import StateGraph, MessagesState, START, END
from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace
from langchain.messages import SystemMessage, HumanMessage

def selerialize_text_for_embedded_with_llm(text: str) -> str:
    """
    Serialize the given text for embedding using a language model.

    Args:
        text (str): The input text to be serialized.
    """
    
    System_message = SystemMessage(
        content="You are a helpful assistant that serializes text for embedding using a language model."
    )
    
    HumanMessage = HumanMessage(
        content=f"""Please serialize the following text for embedding:
        
        {text}
        """ 
    )
    
    inference_msg = HumanMessage(
        content=text
    )
    
    llm = HuggingFacePipeline.from_model_id(
        model_id="openai/gpt-oss-20b",
        task="text-generation",
    )
    
    chat_model = ChatHuggingFace(llm=llm)
    result = chat_model([System_message, inference_msg])
    
    return result