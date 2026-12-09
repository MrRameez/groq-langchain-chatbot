
# LangChain Components: Model, Prompt, Chain, Memory

from groq import Groq
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.memory import ConversationBufferMemory


def get_models(api_key):
    """Groq API se available chat models fetch karta hai."""

    ids = [m.id for m in Groq(api_key=api_key).models.list().data]

    skip = (
        "whisper",
        "tts",
        "guard",
        "prompt-",
        "compound",
        "orpheus",
        "allam"
    )

    good = [
        model for model in ids
        if not any(item in model for item in skip)
    ]

    return sorted(
        good,
        key=lambda model: (not model.startswith("llama"), model)
    )


def create_chain(api_key, model):
    """Memory ke sath LangChain conversation chain banata hai."""

    # 1. MODEL
    llm = ChatGroq(
        groq_api_key=api_key,
        model=model,
        temperature=0.7
    )

    # 2. PROMPT
    prompt = PromptTemplate(
        input_variables=["history", "question"],
        template=(
            "Tum ek friendly AI assistant ho. Jawab short aur clear do.\n"
            "Hamesha sirf Roman Urdu ya English mein likho. "
            "Arabic ya Urdu script kabhi mat likho.\n\n"
            "Purani baatein:\n{history}\n\n"
            "User: {question}\n"
            "AI:"
        )
    )

    # 3. MEMORY
    memory = ConversationBufferMemory(
        memory_key="history"
    )

    # 4. CHAIN
    chain = LLMChain(
        llm=llm,
        prompt=prompt,
        memory=memory
    )

    return chain


def ask(chain, question):
    """AI se response leta hai."""

    return chain.predict(question=question)
