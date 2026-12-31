import pandas as pd
from pathlib import Path

# Load Titanic dataset
dataset_candidates = [
    Path(__file__).with_name("Titanic.csv"),
    Path.home() / "Documents" / "Titanic.csv",
]
dataset_path = next((path for path in dataset_candidates if path.is_file()), None)

if dataset_path is None:
    raise FileNotFoundError(
        "Titanic.csv was not found in the script directory or Documents folder."
    )

df = pd.read_csv(dataset_path)
df.columns = df.columns.str.lower()

# 1. First 10 records
print("First 10 Records:")
print(df.head(10))

# 2. Number of rows
print("\nNumber of Rows:", df.shape[0])

# 3. Number of columns
print("Number of Columns:", df.shape[1])

# 4. Number of passengers
print("Number of Passengers:", len(df))

# 5. Number of survivors
print("Number of Survivors:", df['survived'].sum())

# 6. Average passenger age
print("Average Passenger Age:", df['age'].mean())
