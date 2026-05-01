"""
FAISS-based RAG (Retrieval Augmented Generation) system for AgriMind.
Stores and retrieves agricultural knowledge using vector embeddings.
"""
import os
import pickle
import numpy as np
import faiss
from typing import List, Tuple, Dict, Any
from sentence_transformers import SentenceTransformer
from app.utils.logger import setup_logger
from app.config import config

logger = setup_logger(__name__)

class FAISSVectorStore:
    """
    FAISS-based vector database for storing and retrieving agricultural documents.
    """
    
    def __init__(self, model_name: str = None, index_path: str = None):
        """
        Initialize FAISS vector store.
        
        Args:
            model_name: Name of embedding model from HuggingFace
            index_path: Path to save/load FAISS index
        """
        self.model_name = model_name or config.HUGGINGFACE_MODEL
        self.index_path, self.metadata_path = self._resolve_storage_paths(
            index_path or config.FAISS_INDEX_PATH
        )
        
        # Initialize embedding model
        logger.info(f"Loading embedding model: {self.model_name}")
        self.embedding_model = SentenceTransformer(self.model_name)
        if hasattr(self.embedding_model, "get_embedding_dimension"):
            self.embedding_dim = self.embedding_model.get_embedding_dimension()
        else:
            self.embedding_dim = self.embedding_model.get_sentence_embedding_dimension()
        
        # Initialize or load FAISS index
        self.index = None
        self.metadata = []
        self.documents = []
        
        if os.path.exists(self.index_path):
            self._load_index()
        else:
            self._create_index()

    @staticmethod
    def _resolve_storage_paths(index_path: str) -> Tuple[str, str]:
        """Ensure index and metadata are always stored in separate files."""
        base_path, extension = os.path.splitext(index_path)

        if extension.lower() == ".index":
            return index_path, f"{base_path}_metadata.pkl"
        if extension:
            return index_path, f"{index_path}.metadata.pkl"
        return f"{index_path}.index", f"{index_path}_metadata.pkl"
    
    def _create_index(self):
        """Create a new FAISS index."""
        logger.info(f"Creating new FAISS index with embedding dimension: {self.embedding_dim}")
        self.index = faiss.IndexFlatL2(self.embedding_dim)
        self.metadata = []
        self.documents = []
    
    def _load_index(self):
        """Load existing FAISS index from disk."""
        try:
            logger.info(f"Loading FAISS index from {self.index_path}")
            self.index = faiss.read_index(self.index_path)
            
            if os.path.exists(self.metadata_path):
                with open(self.metadata_path, 'rb') as f:
                    data = pickle.load(f)
                    self.metadata = data.get('metadata', [])
                    self.documents = data.get('documents', [])
                logger.info(f"Loaded {len(self.documents)} documents from index")
            else:
                logger.warning("Metadata file not found, index may be incomplete")
        except Exception as e:
            logger.error(f"Error loading index: {e}. Creating new index.")
            self._create_index()
    
    def add_documents(self, documents: List[Dict[str, str]]):
        """
        Add documents to the vector store.
        
        Args:
            documents: List of dicts with 'content' and optional 'metadata'
        """
        logger.info(f"Adding {len(documents)} documents to FAISS index")
        
        embeddings_list = []
        for doc in documents:
            content = doc.get('content', '')
            if not content:
                continue
            
            # Generate embedding
            embedding = self.embedding_model.encode(content, convert_to_numpy=True)
            embeddings_list.append(embedding)
            
            # Store metadata
            self.documents.append(content)
            self.metadata.append({
                'content': content,
                'title': doc.get('title', 'Unknown'),
                'category': doc.get('category', 'general'),
                'source': doc.get('source', 'unknown')
            })
        
        if embeddings_list:
            # Convert to numpy array
            embeddings_array = np.array(embeddings_list).astype('float32')
            
            # Add to index
            self.index.add(embeddings_array)
            logger.info(f"Index now contains {self.index.ntotal} embeddings")
            
            # Save index
            self._save_index()
    
    def search(self, query: str, k: int = 5) -> List[Tuple[str, float]]:
        """
        Search for relevant documents using similarity search.
        
        Args:
            query: Search query text
            k: Number of results to return
        
        Returns:
            List of (document_content, distance) tuples
        """
        if self.index.ntotal == 0:
            logger.warning("FAISS index is empty")
            return []
        
        # Generate query embedding
        query_embedding = self.embedding_model.encode(query, convert_to_numpy=True)
        query_embedding = np.array([query_embedding]).astype('float32')
        
        # Search
        k = min(k, self.index.ntotal)
        distances, indices = self.index.search(query_embedding, k)
        
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx >= 0 and idx < len(self.documents):
                results.append((self.documents[idx], float(distance)))
        
        logger.debug(f"Search returned {len(results)} results")
        return results
    
    def search_with_metadata(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        """
        Search and return full metadata.
        
        Args:
            query: Search query
            k: Number of results
        
        Returns:
            List of document metadata dicts
        """
        results = self.search(query, k)
        output = []
        
        for content, distance in results:
            # Find matching metadata
            for meta in self.metadata:
                if meta['content'] == content:
                    output.append({
                        **meta,
                        'similarity_score': 1.0 / (1.0 + distance)  # Convert distance to similarity
                    })
                    break
        
        return output
    
    def _save_index(self):
        """Save FAISS index to disk."""
        os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
        
        faiss.write_index(self.index, self.index_path)
        
        with open(self.metadata_path, 'wb') as f:
            pickle.dump({
                'metadata': self.metadata,
                'documents': self.documents
            }, f)
        
        logger.info(f"Index saved to {self.index_path}")
    
    def get_stats(self) -> Dict[str, Any]:
        """Get vector store statistics."""
        return {
            'total_documents': self.index.ntotal,
            'embedding_dimension': self.embedding_dim,
            'embedding_model': self.model_name,
            'index_file_size': os.path.getsize(self.index_path) if os.path.exists(self.index_path) else 0
        }


# Global instance
_vector_store = None

def get_vector_store() -> FAISSVectorStore:
    """Get or create global vector store instance."""
    global _vector_store
    if _vector_store is None:
        _vector_store = FAISSVectorStore()
    return _vector_store

def reset_vector_store():
    """Reset global vector store (useful for testing)."""
    global _vector_store
    _vector_store = None
