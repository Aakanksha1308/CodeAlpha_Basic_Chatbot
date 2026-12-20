
# CodeAlpha Python Internship - Task 4
# Project: Basic Chatbot

# Function to generate chatbot responses
def chatbot_response(user_message):

    # Convert the message to lowercase
    # This makes the chatbot case-insensitive
    user_message = user_message.lower().strip()

    # Check the user's message and return a response
    if user_message == "hello":
        return "Hi!"

    elif user_message == "hi":
        return "Hello!"

    elif user_message == "how are you":
        return "I'm fine, thanks!"

    elif user_message == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand that message."


# Main function to start the chatbot
def start_chatbot():

    print("================================")
    print("       Welcome to Chatbot       ")
    print("================================")
    print("Chatbot: Hello! How can I help you?")
    print("Type 'bye' to end the conversation.")
    print("--------------------------------")

    # Continue the conversation until the user types bye
    while True:

        # Accept input from the user
        user_message = input("You: ")

        # Get the chatbot's response
        response = chatbot_response(user_message)

        # Display the response
        print("Chatbot:", response)

        # Exit the conversation when the user types bye
        if user_message.lower().strip() == "bye":
            break


# Start the chatbot program
start_chatbot()
