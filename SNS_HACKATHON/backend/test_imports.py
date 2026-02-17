import sys
import os

# accurate path setup
sys.path.append(os.getcwd())

try:
    from agents.orchestrator import Orchestrator
    print("Orchestrator imported successfully")
except ImportError as e:
    print(f"Orchestrator import failed: {e}")

try:
    from agents.base_agent import BaseAgent
    print("BaseAgent imported successfully")
except ImportError as e:
    print(f"BaseAgent import failed: {e}")

try:
    import services.ai_service
    print("AIService imported successfully")
except ImportError as e:
    print(f"AIService import failed: {e}")

try:
    import services.vector_service
    print("VectorService imported successfully")
except ImportError as e:
    print(f"VectorService import failed: {e}")
