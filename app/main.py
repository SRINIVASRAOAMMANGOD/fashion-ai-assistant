"""
Main orchestration entrypoint.

Executes the CLI or schedules backend workflows for building the database and recommendation indexes.
"""

from app.utils.config import Config
from app.embeddings.embedder import FashionEmbedder
from app.retrieval.chroma_store import ChromaStore
from app.recommendation.fashion_graph import FashionGraph
from app.recommendation.compatibility_engine import CompatibilityEngine
from app.llm.assistant import FashionAssistant


def run_pipeline() -> None:
    """
    Executes the ingestion and pipeline workflow for the outfit system.
    """
    config = Config()
    print("Initializing Fashion AI Outfit Recommendation System backend pipeline...")

    # Load Embedder
    embedder = FashionEmbedder(model_name=config.clip_model_name)
    embedder.load_model()

    # Load Vector DB
    store = ChromaStore(persist_directory=config.chroma_db_path)
    store.initialize_client()

    # Build Graph
    graph = FashionGraph()
    compat_engine = CompatibilityEngine(graph=graph)

    # Initialize Assistant
    assistant = FashionAssistant(api_key=config.gemini_api_key)

    print("Pipeline initialization completed successfully!")


if __name__ == "__main__":
    run_pipeline()
