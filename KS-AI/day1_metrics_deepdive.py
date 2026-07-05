# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "numpy>=1.26.0",
#     "langchain-core>=0.1.0",
# ]
# ///

import numpy as np
from langchain_core.documents import Document

# 1. Similarity Metric Implementation Functions
def calculate_cosine_similarity(v1: np.ndarray, v2: np.ndarray) -> float:
    """
    Computes Cosine Similarity between two vectors.
    Formula: (A . B) / (||A|| * ||B||)
    Range: [-1, 1] (usually [0, 1] for positive text embeddings). Higher is more similar.
    Focuses only on angle (direction) and ignores magnitude (length).
    """
    dot_prod = np.dot(v1, v2)
    norm_v1 = np.linalg.norm(v1)
    norm_v2 = np.linalg.norm(v2)
    if norm_v1 == 0 or norm_v2 == 0:
        return 0.0
    return float(dot_prod / (norm_v1 * norm_v2))

def calculate_euclidean_distance(v1: np.ndarray, v2: np.ndarray) -> float:
    """
    Computes Euclidean Distance (L2) between two vectors.
    Formula: sqrt(sum((A_i - B_i)^2))
    Range: [0, inf). Lower is closer/more similar.
    Focuses on absolute spatial coordinates. Highly sensitive to vector magnitude/length.
    """
    return float(np.linalg.norm(v1 - v2))

def calculate_dot_product(v1: np.ndarray, v2: np.ndarray) -> float:
    """
    Computes Dot Product between two vectors.
    Formula: A . B = sum(A_i * B_i)
    Range: (-inf, inf). Higher is more similar (if directional alignment exists).
    Focuses on both direction and intensity/magnitude. Highly sensitive to document length.
    """
    return float(np.dot(v1, v2))


# 2. Main Simulation Runner
def run_simulation():
    print("=" * 80)
    print("      REAL-WORLD RAG SEARCH METRICS DEEP DIVE (2D VECTOR DEMO)")
    print("=" * 80)
    print("Scenario context:")
    print("X-Axis: Relevance to 'Security Protocols'")
    print("Y-Axis: Relevance to 'Cloud Infrastructure'")
    print("-" * 80)

    # Define the Query and Documents using LangChain Document structures
    # We will attach the simulated 2D embedding coordinates as metadata on each document.
    query_text = "How do I secure my infrastructure?"
    query_vector = np.array([2.0, 2.0])
    
    docs = [
        Document(
            page_content="Update your infrastructure firewall protocols immediately.",
            metadata={
                "id": "Doc 1 (Short, Security-Focused Bulletin)",
                "vector": np.array([3.0, 3.0])
            }
        ),
        Document(
            page_content="Cloud configuration manual detailing instance sizes, VPCs, and routing...",
            metadata={
                "id": "Doc 2 (Verbose, Cloud-Heavy Whitepaper)",
                "vector": np.array([1.0, 14.0])
            }
        ),
        Document(
            page_content="The Comprehensive Encyclopedia of Infrastructure Security and Protocols...",
            metadata={
                "id": "Doc 3 (Massive, Highly-Relevant Encyclopedia)",
                "vector": np.array([80.0, 80.0])
            }
        ),
        Document(
            page_content="Hello, welcome!",
            metadata={
                "id": "Doc 4 (Irrelevant Greeting)",
                "vector": np.array([1.0, 1.0])
            }
        )
    ]

    print(f"Query Vector (Q) : {query_vector.tolist()} | \"{query_text}\"")
    for doc in docs:
        vec_list = doc.metadata["vector"].tolist()
        print(f"{doc.metadata['id']:<45}: {vec_list} | Magnitude: {np.linalg.norm(doc.metadata['vector']):.2f}")
    print("-" * 80)

    # --- SIMULATION 1: COSINE SIMILARITY ---
    print("\n[1] COSINE SIMILARITY (Direction/Angle Focus - Higher is Better)")
    cosine_results = []
    for doc in docs:
        score = calculate_cosine_similarity(query_vector, doc.metadata["vector"])
        cosine_results.append((doc.metadata["id"], score))
    
    # Sort descending (highest score first)
    cosine_results.sort(key=lambda x: x[1], reverse=True)
    for rank, (doc_id, score) in enumerate(cosine_results, 1):
        print(f" Rank {rank}: {doc_id:<45} | Score: {score:.6f}")
    
    print("\nAnalysis: Cosine similarity normalizes the vectors. It correctly ranks Doc 1 and Doc 3 as equal first")
    print("place because their direction is identical (angle of 0 degrees with the query).")
    print("It successfully ignores the massive length difference between Doc 1 (short bulletin) and Doc 3 (encyclopedia).")
    print("-" * 80)


    # --- SIMULATION 2: EUCLIDEAN L2 DISTANCE ---
    print("\n[2] EUCLIDEAN L2 DISTANCE (Spatial Distance - Lower is Better)")
    euclidean_results = []
    for doc in docs:
        score = calculate_euclidean_distance(query_vector, doc.metadata["vector"])
        euclidean_results.append((doc.metadata["id"], score))
    
    # Sort ascending (lowest distance first)
    euclidean_results.sort(key=lambda x: x[1])
    for rank, (doc_id, score) in enumerate(euclidean_results, 1):
        print(f" Rank {rank}: {doc_id:<45} | Distance: {score:.6f}")

    print("\nAnalysis: Euclidean L2 measures distance in absolute coordinates.")
    print("Notice the disaster! Doc 4 (Irrelevant Greeting) ranks 1st because [1, 1] is spatially closer to [2, 2]")
    print("than the massive, highly relevant Doc 3 ([80, 80]), which gets pushed way out into space.")
    print("Without normalization, L2 distance fails in RAG with varying document lengths.")
    print("-" * 80)


    # --- SIMULATION 3: UNNORMALIZED DOT PRODUCT ---
    print("\n[3] UNNORMALIZED DOT PRODUCT (Direction + Magnitude Focus - Higher is Better)")
    dot_results = []
    for doc in docs:
        score = calculate_dot_product(query_vector, doc.metadata["vector"])
        dot_results.append((doc.metadata["id"], score))
        
    # Sort descending
    dot_results.sort(key=lambda x: x[1], reverse=True)
    for rank, (doc_id, score) in enumerate(dot_results, 1):
        print(f" Rank {rank}: {doc_id:<45} | Score: {score:.6f}")

    print("\nAnalysis: Dot Product multiplies coordinates directly without scaling them.")
    print("Doc 3 (Massive Encyclopedia) wins by a landslide (Score: 320.0 vs Doc 1's 12.0) simply because it is extremely long.")
    print("If vectors are not normalized, Dot product heavily biases results towards long, verbose documents.")
    print("-" * 80)


    # --- SIMULATION 4: NORMALIZED DOT PRODUCT ---
    print("\n[4] NORMALIZED DOT PRODUCT (The Production Fix - Higher is Better)")
    # Normalize the query vector
    q_norm = query_vector / np.linalg.norm(query_vector)
    
    normalized_results = []
    for doc in docs:
        v = doc.metadata["vector"]
        v_norm = v / np.linalg.norm(v)
        score = float(np.dot(q_norm, v_norm))
        normalized_results.append((doc.metadata["id"], score))
        
    # Sort descending
    normalized_results.sort(key=lambda x: x[1], reverse=True)
    for rank, (doc_id, score) in enumerate(normalized_results, 1):
        print(f" Rank {rank}: {doc_id:<45} | Score: {score:.6f}")

    print("\nAnalysis: By forcing vector magnitudes to exactly 1.0 (normalization):")
    print("1. Dot Product yields values mathematically identical to Cosine Similarity.")
    print("2. It prevents length bias, letting Doc 1 and Doc 3 share the top spot again.")
    print("3. In production, computing a simple dot product on normalized vectors is extremely fast")
    print("   since it bypasses square roots and divisions during search time.")
    print("=" * 80)

if __name__ == "__main__":
    run_simulation()
