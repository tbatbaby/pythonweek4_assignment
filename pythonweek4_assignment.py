# Program that reads a file and writes a modified version to a new file.
def main():
    # Step 1: Ask user for input file name
    filename = input("Enter the filename to read: ")

    try:
        # Step 2: Opening and reading the file.
        with open(filename, "r") as infile:
            content = infile.read()

        # Step 3: Modifying the content to upper case.
        modified_content = content.upper()

        # Step 4: Writing to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f" Modified file has been saved as '{new_filename}'")

    except FileNotFoundError:
        print(" Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print(" Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
