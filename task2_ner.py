"""
Task 2 — Extracting Key Information (Named Entity Recognition)

Description:
Use SpaCy to identify and visualize entities (e.g., PRODUCT, DATE, ORDER_ID)
from customer queries and map them to backend actions.

Tools: SpaCy, displaCy, Python
Expected outcome: A script that tags and prints entities, and maps them to actions.
"""

# ============================================================
# Step 1 — Import Dependencies
# ============================================================
import spacy
from spacy import displacy

# ============================================================
# Step 2 — Load SpaCy English Model
# ============================================================
print("📦 Loading SpaCy model...")
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("⚙️ Model not found. Downloading 'en_core_web_sm'...")
    import os
    os.system("python -m spacy download en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")
print("✅ SpaCy model loaded successfully!\n")

# ============================================================
# Step 3 — Sample Customer Queries
# ============================================================
queries = [
    "Do you have the iPhone 15 in stock?",
    "Track order #45829 please.",
    "I want to return my Galaxy S22 order.",
    "Schedule delivery for November 12.",
    "Is my order ID 12345 shipped yet?"
]

print("✅ Sample queries loaded.\n")

# ============================================================
# Step 4 — Extract Entities
# ============================================================
def extract_entities(doc):
    """Return extracted entities as (text, label) pairs."""
    entities = []
    for ent in doc.ents:
        entities.append((ent.text, ent.label_))
    return entities

print("🔍 Extracting Entities from Queries...\n")

for query in queries:
    doc = nlp(query)
    ents = extract_entities(doc)
    print(f"💬 Query: {query}")
    if ents:
        for text, label in ents:
            print(f"   • {text} ({label})")
    else:
        print("   • No entities found.")
    print()

# ============================================================
# Step 5 — Simple Visualization (Optional Console Version)
# ============================================================
def visualize_entities_text(doc):
    """Show entity text and label in console-friendly format."""
    if doc.ents:
        for ent in doc.ents:
            print(f"   • {ent.text} ({ent.label_})")
    else:
        print("   • No entities found")

# Example visualization for one query
print("🎨 Example Visualization (Console Text):")
doc = nlp("Do you have the iPhone 15 in stock?")
visualize_entities_text(doc)
print()

# ============================================================
# Step 6 — Map Entities to Backend Actions
# ============================================================
def track_order(order_id):
    return f"📦 Tracking order {order_id}..."

def check_product_availability(product_name):
    return f"🛒 Checking availability for {product_name}..."

def handle_date_request(date_text):
    return f"🗓️ Scheduling or referencing date: {date_text}"

ENTITY_ACTION_MAP = {
    "PRODUCT": check_product_availability,
    "ORDER_ID": track_order,
    "DATE": handle_date_request,
}

print("⚙️ Mapping Entities to Backend Actions...\n")

for query in queries:
    doc = nlp(query)
    print(f"💬 Query: {query}")

    if not doc.ents:
        print("   • No entities found.")
        continue

    for ent in doc.ents:
        label = ent.label_
        text = ent.text
        if label in ENTITY_ACTION_MAP:
            action_func = ENTITY_ACTION_MAP[label]
            print(f"   • {text} ({label}) → {action_func(text)}")
        else:
            print(f"   • {text} ({label}) → No mapped action.")
    print()

print("✅ Task 2 (NER) Completed Successfully!")
