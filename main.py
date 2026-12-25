from src.agents.agent import agent

def main():

    while True:
        question = input("Please enter your question (or 'quit' to exit): ")
        if question.lower() == "quit":
            break
        config = {"configurable": {"thread_id": "terminal"}}
        try : 
            result = agent.invoke(
            {"messages": [{"role": "user", "content": question}]},
            config=config,
            )
            print(result["messages"][-1].content)
        except Exception as e:
            print(f"An error occurred: {e}")



if __name__ == "__main__":
    main()
