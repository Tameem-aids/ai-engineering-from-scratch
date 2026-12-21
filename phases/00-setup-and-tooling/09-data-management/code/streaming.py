from datasets import load_dataset

dataset = load_dataset(
    "stanfordnlp/imdb",
    split="train",
    streaming=True
)

for i, example in enumerate(dataset):
    print(f"Review {i + 1}:")
    print(example["text"][:200])
    print("-" * 50)

    if i >= 4:
        break