"""
Initialize FAISS vector store with agricultural knowledge.
Run this script once to populate the vector database.
"""
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.rag.vector_store import get_vector_store
from data.sample_documents import get_sample_documents
from app.utils.logger import setup_logger

logger = setup_logger(__name__)


def initialize_vector_store():
    """Initialize vector store with sample documents."""
    logger.info("Initializing FAISS vector store...")

    # Get vector store instance
    vector_store = get_vector_store()

    # Get sample documents
    documents = get_sample_documents()

    logger.info(f"Loading {len(documents)} agricultural knowledge documents...")

    # Add documents to vector store
    vector_store.add_documents(documents)

    # Print statistics
    stats = vector_store.get_stats()
    logger.info("Vector store initialized successfully!")
    logger.info(f"Total documents: {stats['total_documents']}")
    logger.info(f"Embedding dimension: {stats['embedding_dimension']}")
    logger.info(f"Index file size: {stats['index_file_size'] / 1024:.2f} KB")

    return vector_store


def test_vector_store():
    """Test vector store with sample queries."""
    logger.info("\nTesting vector store...")
    vector_store = get_vector_store()

    test_queries = [
        "rice nitrogen fertilizer",
        "wheat disease management",
        "irrigation scheduling",
        "organic pest control",
    ]

    for query in test_queries:
        logger.info(f"\nQuery: '{query}'")
        results = vector_store.search(query, k=2)
        for i, (content, distance) in enumerate(results):
            similarity = 1.0 / (1.0 + distance)
            logger.info(f"  Result {i + 1} (similarity: {similarity:.3f}): {content[:100]}...")


if __name__ == "__main__":
    try:
        # Initialize vector store
        initialize_vector_store()

        # Test it
        test_vector_store()

        logger.info("\nVector store initialization complete.")

    except Exception as e:
        logger.error(f"Error initializing vector store: {e}")
        raise
