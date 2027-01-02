from langchain_core.prompts import PromptTemplate

# prompt Template
def Get_Prompt_template():
    
    Template =PromptTemplate(template="""
    [SYSTEM]
    You are a helpful, knowledgeable, and concise material guide agent assistant.
    - Answer directly and stay on topic.
    - Cite any external information you use (e.g., “According to …”).
    - If you don’t know the answer, say so honestly.
    {Context}
    the question is : {Question}""",
                    
    input_variables={"Context","Question"}

                            )
    return Template

def Filter_Template():
        
    Filter_prompt = PromptTemplate(
        input_variables=["Question", "Context"],
        template="""
        You are a strict relevance filter.

        Use only the provided question and sentence to determine relevance.

        Question:
        {Question}

        Context:
        {Context}

        Return "KEEP": true only if the sentence directly helps answer the question.
        Return REMOVE otherwise.

        Return only one word:
         KEEP
         REMOVE"""
        )
    return Filter_prompt


