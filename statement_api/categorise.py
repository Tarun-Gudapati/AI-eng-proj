import csv
import anthropic
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

client = anthropic.Anthropic()

categories_allowed=["income","housing","groceries","transport","fees","gambling"]

def find_category(path):
    with open(path,mode="r",encoding="utf-8")as file:
        reader=csv.DictReader(file)
        for row in reader:
            transaction=row["description"]
            category=find_category_for_transaction(transaction,categories_allowed)
            row["category"]=category
    return reader
def find_category_for_transaction(transaction,categories_allowed):
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2000,
        messages=[{"role": "user", "content": f"Categorise the following transaction: {transaction} using the following categories: {categories_allowed}reply only with category word and exact match with  the transaction in json format , with the whole transaction in the response"}]
    )
    text = "".join(
        block.text for block in response.content if block.type == "text"
    ).strip()

    print(text)
    return text if text in categories_allowed else None

def main():
    csv_path=Path(__file__).parent.parent / "statement_project" / "statement.csv"
    find_category(csv_path)

if __name__ == "__main__":
    main()