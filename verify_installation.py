# verify_installation.py
import sys
import importlib

packages = [
    "numpy",
    "pandas",
    "matplotlib",
    "seaborn",
    "sklearn",         
    "skfuzzy",          
    "cv2",              
    "jupyter",
    "jupyterlab",
    "ipykernel",
    "joblib",
    "dill",
    "nltk",
    "spacy",
    "tensorflow",
    "torch",
    "torchvision",
    "tensorflow_datasets",
    "transformers",
    "flask",
    "fastapi"
]

for pkg in packages:
    try:
        m = importlib.import_module(pkg)
        print(f"{pkg}: OK, version = {getattr(m, '__version__', 'unknown')}")
    except Exception as e:
        print(f"{pkg}: ERROR -> {e}")

print("Python:", sys.version)
