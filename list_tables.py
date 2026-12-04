import os

data_folder = '/Users/smith/Documents/fire-project1/data/'

txt_files = [f for f in os.listdir(data_folder) if f.endswith('.txt')]
txt_files.sort()

for filename in txt_files:
    filepath = os.path.join(data_folder, filename)
    print(f"\n=== {filename} ===")
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        header = f.readline().strip()
        print(f"Header: {header}")
        for i in range(2):
            row = f.readline().strip()
            if row:
                print(f"Row {i+1}: {row[:200]}")