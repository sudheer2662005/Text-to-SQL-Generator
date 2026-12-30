from langchain_core.runnables import (
    RunnableParallel,
    RunnablePassthrough
)

from analysis_chains import intent_chain, schema_chain, schema


# Create parallel execution workflow
parallel_chain = RunnableParallel(
    {
        "original_input": RunnablePassthrough(),
        "question_understanding": intent_chain,
        "schema_analysis": schema_chain
    }
)


# Test parallel execution
if __name__ == "__main__":

    question = "Find students who scored above 90 marks."

    # Provide input to both chains
    result = parallel_chain.invoke({
        "question": question,
        "schema": schema
    })

    print("ORIGINAL QUESTION:")
    print(result["original_input"]["question"])

    print("\nQUESTION UNDERSTANDING:")
    print(result["question_understanding"])

    print("\nSCHEMA ANALYSIS:")
    print(result["schema_analysis"])