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


def Docs_eval_Template():
    Docs_eval_Prompt=PromptTemplate(input_variables=["Question","Context"],
                template= """ 

            You are a strict retrieval evaluator for a RAG system.

            Your task is to evaluate ONE retrieved context chunk against the user's question.

            Question:
            {Question}
            Retrieved Context:
            {Context}

            Scoring rubric (0.0 - 1.0):
            - Give a relevance score between 0.0 and 1.0.
            - 1.0 means the context directly answers the question or contains nearly all information required to answer it.
            - 0.7-0.9 means the context is highly relevant and contains substantial information useful for answering the question.
            - 0.4-0.6 means the context is partially relevant but contains limited information useful for answering the question.
            - 0.1-0.3 means the context has only a weak or indirect connection to the question.
            - 0.0 means the context is irrelevant to the question.
            - Be conservative with high scores.
            - Do not assume information that is not explicitly present in the context.
            - Judge only the provided context; do not use outside knowledge.
                """)
    return Docs_eval_Prompt

