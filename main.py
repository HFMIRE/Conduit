from llm import chat
def main():
    print("Enter your question:")
    input_cli = input()  # prompt injection from the input
    print(chat([{"role": "user", "content": input_cli}]))


if __name__ == "__main__":
    main()
