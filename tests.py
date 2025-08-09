from functions.run_python import run_python_file

if __name__ == "__main__":
    print("Run main.py:")
    print(run_python_file("calculator", "main.py"))
    print()

    print("Run main.py with argument ['3 + 5']:")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print()

    print("Run tests.py:")
    print(run_python_file("calculator", "tests.py"))
    print()

    print("Outside working directory (../main.py):")
    print(run_python_file("calculator", "../main.py"))
    print()

    print("Non-existent file:")
    print(run_python_file("calculator", "nonexistent.py"))
    print()

