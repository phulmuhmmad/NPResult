import neb_result
import see_result
def banner():
    print("Hello, welcome to the result display program!")
    print("This is a program for displaying results.")
def main():
    banner()
    while True:
        print("Please select the type of result you want to see:")
        print("1. NEB Result")
        print("2. See Result")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ")
        if choice == '1':
            neb_result.display_neb_result()
        elif choice == '2':
            see_result.display_see_result()
        elif choice == '3':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":    main()
