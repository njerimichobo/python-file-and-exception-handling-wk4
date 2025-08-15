def main():
    # Ask the user for the name of the file to read
    filename = input("original.txt ")

    try:
        # Try to open and read the file
        with open(filename, 'r') as file:
            content = file.read()
            print("\nFile read successfully!\n")
            print("Original Content:")
            print(content)

    except FileNotFoundError:
        # If the file doesn't exist, show an error
        print("❌ Error: That file does not exist.")
        return
    except IOError:
        # If there's any other problem reading the file
        print("❌ Error: Could not read the file.")
        return

    # Change the content -  make it all uppercase
    modified_content = content.upper()

    # Create a new file name for the output
    new_filename = "modified_" + filename

    try:
        # Try to write the modified content to the new file
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)
            print(f"\n✅ Modified content was saved to '{new_filename}'.")

    except IOError:
        # If there's a problem writing the file
        print("❌ Error: Could not write to the new file.")

# Run the program
main()
