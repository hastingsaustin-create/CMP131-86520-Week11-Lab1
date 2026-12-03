# Austin Hastings
# CMP 131-86520
# 11
# Lab1
# File Operations
# 3 Dec 2026


def main():

    print("Text File Operations")
    print("--------------------")

    content = input("Enter content to write to the file: ")

    with open("my_file.txt", "w") as file:
        file.write(content)

    with open("my_file.txt", "r") as file:
        print()
        print("Original File Content:")
        print(file.read())

    print()
    additional_content = input("Enter additional content: ")

    with open("my_file.txt", "a") as file:
        file.write("\n" + additional_content)

    with open("my_file.txt", "r") as file:
        print()
        print("Updated File Content:")
        print(file.read())

    print()
    print("File operations completed successfully.")

main()