from pathlib import Path
from urllib.request import urlretrieve

URL = 'https://huggingface.co/datasets/bitext/Bitext-travel-llm-chatbot-training-dataset/resolve/main/bitext-travel-llm-chatbot-training-dataset.csv'
DEST = Path(__file__).resolve().parents[1] / "data" / "travel_dataset.csv"

def main():
    DEST.parent.mkdir(exist_ok=True)
    temporary = DEST.with_suffix(".tmp")
    try:
        urlretrieve(URL, temporary)
        temporary.replace(DEST)
    finally:
        temporary.unlink(missing_ok=True)
    print(f"Dataset salvo em {DEST}")

if __name__ == "__main__":
    main()
