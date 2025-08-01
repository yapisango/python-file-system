import csv
import json

# Sample data
txt_data = "I like Pizza!"
employees = ["John Doe", "Jane Smith", "Alice Johnson"]
employee_dicts = [
    {"name": "Jane Smith", "age": 25, "department": "Marketing"},
    {"name": "Alice Johnson", "age": 28, "department": "HR"},
    {"name": "John Doe", "age": 30, "department": "Sales"}
]
employee_csv = [
    ["Name", "Age", "Job"],
    ["John Doe", 30, "Sales"],
    ["Jane Smith", 25, "Marketing"],
    ["Alice Johnson", 28, "HR"]
]

# File paths
file_path = "stuff/test.txt"
file_path1 = "stuff/test.txt1"
file_path2 = "stuff/test.json"
file_path3 = "stuff/test.csv"

try:
    # 1. Write plain text
    with open(file_path, 'w') as file:
        file.write("\n" + txt_data)
    print(f"Data written to {file_path}")

    # 2. Write list of names
    with open(file_path1, 'w') as file:
        for emp in employees:
            file.write(emp + "\n")
    print(f"Employees written to {file_path1}")

    # 3. Write list of dictionaries as JSON
    with open(file_path2, 'w') as file:
        json.dump(employee_dicts, file, indent=4)
    print(f"JSON data written to {file_path2}")

    # 4. Write tabular employee data to CSV
    with open(file_path3, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(employee_csv)
    print(f"CSV data written to {file_path3}")

    with open(file_path, 'r') as file:
        print("Contents of test.txt:")
        print(file.read())

    with open(file_path1, 'r') as file:
        print("Contents of test.txt1:")
        print(file.read())

    with open(file_path2, 'r') as file:
        print("Contents of test.json:")
        content = json.load(file)
        print(file.read())
        print(content["key"])

    with open(file_path3, 'r') as file:
        print("Contents of test.csv:")
        content = file.read()
        print(content)

        for line in content.splitlines():
            print(content["key"])

except FileNotFoundError:
    print("One or more file paths were not found.")
except Exception as e:
    print("An error occurred:", e)
except PermissionError:
    print("Permission denied. Please check your file permissions.")
