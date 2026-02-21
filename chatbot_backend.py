from langchain.memory import ConversationSummaryBufferMemory
from langchain.chains import ConversationChain
from langchain_aws.chat_models import ChatBedrockConverse

# Write a function for invoking model - Client Connect with bedrock with profile, model and config params

def create_llm():
    llm = ChatBedrockConverse(
        credentials_profile_name="default",
        model_id= "amazon.nova-micro-v1:0",
        temperature= 0.1,
        max_tokens= 1000,
    )
    return llm


# Create a function for CoversationBufferMemory (llm and max token limit) since LLMs are stateless

def create_memory(llm):
    memory=ConversationSummaryBufferMemory(
        llm=llm, 
        max_token_limit=1000
    )
    return memory


# Create a function for ConversationChain (Input + Memory) - All the components are connected
def create_conversation_chain(llm, memory):
    llm_conversation = ConversationChain(
        llm=llm, 
        memory=memory,
        verbose=True)
    return llm_conversation


# This is for local testing without front end
# llm = create_llm()
# memory = create_memory(llm)
# conversation = create_conversation_chain(llm, memory)

# response = conversation.invoke({"input": "What is Generative AI?"})

# print(response["response"])