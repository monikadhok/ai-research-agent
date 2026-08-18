import sys
from dotenv import load_dotenv
from app.agent import Agent


def main():
    load_dotenv()
    agent = Agent()

    query = (
        sys.argv[1]
        if len(sys.argv) > 1
        else "What is 17% of 8,450, and what would that be if doubled?"
    )

    print(f"User Query: {query}\n" + "-" * 50)
    final_answer = agent.run(query)
    print("-" * 50 + f"\nFinal Answer:\n{final_answer}")


if __name__ == "__main__":
    main()
