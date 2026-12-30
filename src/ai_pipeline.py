from sql_generator import generate_sql
from query_processor import process_query


def ask_database(question):

    # Step 1: Generate SQL
    sql_query = generate_sql(question)

    print("\nGENERATED SQL:")
    print(sql_query)

    # Step 2: Validate and execute SQL
    result = process_query(sql_query)

    # Step 3: Display results
    if result["success"]:

        print("\nDATABASE RESULTS:")
        print("COLUMNS:", result["columns"])

        for row in result["results"]:
            print(row)

    else:
        print("\nERROR:", result["message"])


# Main program
if __name__ == "__main__":

    print("=" * 45)
    print("       TEXT-TO-SQL GENERATOR")
    print("=" * 45)

    while True:

        question = input(
            "\nAsk a question about students (or type exit): "
        )

        if question.lower() == "exit":
            print("Thank you for using Text-to-SQL Generator!")
            break

        if not question.strip():
            print("Please enter a question.")
            continue

        try:
            print("\nPROCESSING YOUR QUESTION...")
            ask_database(question)

        except Exception as error:
            print("\nSomething went wrong:", error)