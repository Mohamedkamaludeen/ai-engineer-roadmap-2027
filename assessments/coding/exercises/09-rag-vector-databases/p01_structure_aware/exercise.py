"""Structure-aware chunker (task 09.p01)

The problem is described in assessments/coding/09-rag-vector-databases.md
"""
def chunk_markdown(text, max_words, overlap=0):
    raise NotImplementedError


if __name__ == "__main__":
    handbook = """# Refunds
Physical goods can be returned within 30 days of delivery.

## Digital goods
Downloads are refundable only if the file is defective.

Contact support with the order number and a screenshot.

# Shipping
Orders ship within two working days.
"""
    for chunk in chunk_markdown(handbook, max_words=12):
        print(chunk["id"], " > ".join(chunk["path"]), "|", chunk["text"])
