def shutdown():
    # Ask the user for input
    user_input = input("Do you want to shut down? (Yes/No): ")
    
    # Check conditions
    if user_input == "Yes":
        print("shutting down")
    elif user_input == "No":
        print("abort shut down")
    else:
        print("sorry")

# Call the function
shutdown()
