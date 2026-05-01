"""
Knowledge Retrieval Agent for AgriMind.
Retrieves relevant agricultural knowledge using FAISS RAG.
"""
from typing import Dict, Any, List
from datetime import datetime
from app.utils.logger import setup_logger
from app.rag.vector_store import get_vector_store

logger = setup_logger(__name__)

class KnowledgeRetrievalAgent:
    """
    Agent responsible for retrieving relevant agricultural knowledge
    from the FAISS vector database.
    """
    
    def __init__(self):
        self.name = "KnowledgeRetrievalAgent"
        self.role = "Knowledge Management Specialist"
        self.goal = "Retrieve relevant agricultural knowledge for decision making"
        self.vector_store = get_vector_store()
    
    def retrieve_knowledge(self,
                          query: str,
                          crop_type: str,
                          context_type: str = "general",
                          num_results: int = 5) -> Dict[str, Any]:
        """
        Retrieve relevant knowledge from vector database.
        
        Args:
            query: Search query
            crop_type: Type of crop for context
            context_type: Type of knowledge (general, disease, soil, weather, etc.)
            num_results: Number of results to retrieve
        
        Returns:
            Retrieved knowledge with metadata and confidence
        """
        logger.info(f"Retrieving knowledge for query: {query}")
        
        # Construct enhanced query with crop context
        enhanced_query = f"{crop_type} {query} {context_type}"
        
        # Search vector store
        search_results = self.vector_store.search_with_metadata(
            enhanced_query,
            k=num_results
        )
        
        # Format results
        formatted_results = self._format_results(search_results)
        
        # Calculate average relevance score
        avg_relevance = sum([r.get('similarity_score', 0) for r in search_results]) / len(search_results) if search_results else 0
        
        return {
            "agent_name": self.name,
            "role": self.role,
            "query": query,
            "crop_type": crop_type,
            "knowledge_chunks": formatted_results,
            "num_results": len(formatted_results),
            "average_relevance": float(avg_relevance),
            "metadata": {
                "context_type": context_type,
                "vector_store_size": self.vector_store.get_stats()['total_documents'],
                "timestamp": datetime.now().isoformat()
            }
        }
    
    def retrieve_for_crop(self,
                         crop_type: str,
                         information_needed: str,
                         num_results: int = 3) -> Dict[str, Any]:
        """
        Retrieve crop-specific information.
        
        Args:
            crop_type: Type of crop
            information_needed: Type of info (planting, care, disease, harvesting)
            num_results: Number of results
        
        Returns:
            Crop-specific knowledge
        """
        query = f"{crop_type} {information_needed} guide practices"
        return self.retrieve_knowledge(query, crop_type, information_needed, num_results)
    
    def retrieve_for_problem(self,
                            crop_type: str,
                            problem: str,
                            num_results: int = 3) -> Dict[str, Any]:
        """
        Retrieve solution knowledge for specific problem.
        
        Args:
            crop_type: Type of crop
            problem: Problem description
            num_results: Number of results
        
        Returns:
            Solution knowledge
        """
        query = f"{crop_type} {problem} treatment solution remedy"
        return self.retrieve_knowledge(query, crop_type, "problem_solution", num_results)
    
    def _format_results(self, results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Format search results for presentation."""
        formatted = []
        
        for result in results:
            formatted.append({
                'content': result.get('content', '')[:500],  # Truncate for readability
                'title': result.get('title', 'Unknown'),
                'category': result.get('category', 'general'),
                'source': result.get('source', 'unknown'),
                'relevance_score': round(result.get('similarity_score', 0), 3),
                'full_content': result.get('content', '')
            })
        
        return formatted
    
    def get_vector_store_status(self) -> Dict[str, Any]:
        """Get status of vector store."""
        stats = self.vector_store.get_stats()
        
        return {
            "agent_name": self.name,
            "vector_store_status": {
                "total_documents": stats['total_documents'],
                "embedding_model": stats['embedding_model'],
                "embedding_dimension": stats['embedding_dimension'],
                "index_size_mb": round(stats['index_file_size'] / (1024 * 1024), 2)
            },
            "timestamp": datetime.now().isoformat()
        }
