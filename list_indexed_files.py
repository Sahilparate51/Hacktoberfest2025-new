# list_indexed_files.py
"""
Feature: List all indexed code files in the MCP graph database.
Author: Sahil Sanjay Parate
Hacktoberfest 2025 Contribution
"""

from database import GraphDB  # Assuming GraphDB is the database handler in CodeGraphContext

def list_indexed_files():
    """
    Fetch and print all files indexed in the graph database.
    """
    db = GraphDB()
    files = db.query_files()  # This should return a list of file paths or nodes
    if not files:
        print("No files indexed yet.")
        return
    print("Indexed Files in Graph Database:")
    for f in files:
        print(f" - {f}")

if __name__ == "__main__":
    list_indexed_files()
