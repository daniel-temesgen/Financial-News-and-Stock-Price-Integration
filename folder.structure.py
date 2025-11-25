import os

folders = [
    ".github/workflows",
    ".vscode",
    "data/raw",
    "src",
    "notebooks",
    "tests",
    "scripts"
]

files = {
    ".github/workflows/unittests.yml": "",
    ".vscode/settings.json": "",
    ".gitignore": "",
    "requirements.txt": "",
    "README.md": "",
    "src/__init__.py": "",
    "src/data_loader.py": "",
    "src/sentiment.py": "",
    "src/technical_indicators.py": "",
    "notebooks/01_eda_task1.ipynb": "",
    "notebooks/02_technical_analysis.ipynb": "",
    "notebooks/03_sentiment_correlation.ipynb": "",
    "tests/__init__.py": "",
    "tests/test_sentiment.py": "",
    "scripts/download_stock_data.py": ""
}

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Create files
for file_path, content in files.items():
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

print("Folder structure created successfully!")
