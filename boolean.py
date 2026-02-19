import argparse
import os

def main():
    # 1. Initialize the Argument Parser (The "Parameters" block)
    parser = argparse.ArgumentParser(description="Jenkins-style Parameter Experiment")

    # Boolean Parameter (Task: RUN_TEST)
    # action="store_true" means if --run-test is present, it's True. Otherwise, False.
    parser.add_argument('--run-test', action='store_true', help="Check to run tests")

    # Choice Parameter (Task: ENV)
    parser.add_argument('--env', choices=['DEV', 'TEST', 'PROD'], default='DEV', 
                        help="Select Environment (DEV, TEST, PROD)")

    # String Parameter (Task: BUILD_NAME)
    parser.add_argument('--build-name', type=str, default='Final_Build', 
                        help="Enter the Build Name")

    args = parser.parse_args()

    # --- Task: Display Workspace (Environment Variable) ---
    # In Python, we use os.getcwd() to show the current working directory
    print(f"Current Workspace Path: {os.getcwd()}")

    # --- Task: Execute Logic based on Boolean ---
    if args.run_test:
        print(">>> Status: Running Test...")
    else:
        print(">>> Status: Skipping Tests.")

    # --- Task: Print Choice and String ---
    print(f"Selected Environment: {args.env}")
    print(f"Build Name: {args.build_name}")

    # --- Task: Create a file with BUILD_NAME as content ---
    file_name = "build_info.txt"
    with open(file_name, "w") as f:
        f.write(args.build_name)
    print(f"File '{file_name}' created successfully.")

if __name__ == "__main__":
    main()