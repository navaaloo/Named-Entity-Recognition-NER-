# 🧠 Task 2 — Extracting Key Information (Named Entity Recognition)

## 🎯 Project Overview

This task demonstrates how to use **SpaCy** for **Named Entity Recognition (NER)** to extract meaningful entities like **product names**, **order IDs**, and **dates** from customer queries.  
These extracted entities are then mapped to backend actions, simulating how a customer support chatbot or AI assistant might handle real user requests.

## 🧩 Objectives

- Identify key entities such as `PRODUCT`, `ORDER_ID`, and `DATE` from customer text.
- Visualize the extracted entities.
- Map detected entities to backend actions (e.g., tracking orders or checking availability).

## ⚙️ Tools & Libraries

- **Python 3.10+**
- **SpaCy** (for NLP and entity recognition)
- **displaCy** (for visualization)
- **Built-in Python functions**

## 🧠 Features Implemented

✅ Entity extraction using SpaCy  
✅ Inline text visualization of entities  
✅ Mapping of entities to backend actions  
✅ Example simulation of customer queries  
✅ Error-free console-based execution (no Jupyter or Streamlit needed)

pip install spacy
python -m spacy download en_core_web_sm
