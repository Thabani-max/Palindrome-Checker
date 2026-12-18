# Palindrome Checker Function
def palindrome_checker():
    """
    This function checks if the input provided by the user is a palindrome.
    """

    # Take input from the user
    user_input = input("Enter a string to check if it's a palindrome: ")

    # Clean the input by removing non-alphanumeric characters and converting
    # to lowercase
    cleaned_input = "".join(
        char.lower() for char in user_input if char.isalnum()
        )

    # Check if the cleaned input is equal to its reverse
    if cleaned_input == cleaned_input[::-1]:
        print(f'"{user_input}" is a palindrome.')
    else:
        print(f'"{user_input}" is not a palindrome.')


# Call the palindrome checker function
palindrome_checker()
