"""
Handles all interaction with the local ChromaDB vector database.
"""

import json
import os
import chromadb

from src.config import DATA_FILE_PATH, CHROMA_DB_PATH

COLLECTION_NAME = "sports_facts"


def get_client():
    """Returns a persistent ChromaDB client."""
    return chromadb.PersistentClient(path=CHROMA_DB_PATH)


def get_collection():
    """Creates or returns the sports collection."""
    client = get_client()

    return client.get_or_create_collection(
        name=COLLECTION_NAME
    )


def setup_and_populate_db():
    """
    Loads sports facts from JSON and stores them in ChromaDB.
    """

    collection = get_collection()

    if collection.count() > 0:
        print(f"Database already contains {collection.count()} facts.")
        return

    if not os.path.exists(DATA_FILE_PATH):
        raise FileNotFoundError(DATA_FILE_PATH)

    with open(DATA_FILE_PATH, "r", encoding="utf-8") as file:
        facts = json.load(file)

    documents = []
    metadatas = []
    ids = []

    for i, item in enumerate(facts):
        documents.append(item["fact"])
        metadatas.append({"sport": item["sport"]})
        ids.append(f"fact_{i}")

    collection.add(
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )

    print(f"Inserted {len(documents)} facts into ChromaDB.")


def query_historic_facts(sport, query_text, n_results=3):
    """
    Returns the most relevant facts for the selected sport.
    """

    collection = get_collection()

    if collection.count() == 0:
        return []

    results = collection.query(
        query_texts=[query_text],
        where={"sport": sport},
        n_results=n_results,
    )

    return results["documents"][0]