# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "numpy>=1.26.0",
#     "langchain-core>=0.1.0",
# ]
# ///

import numpy as np
from langchain_core.documents import Document

def calculate_cosine_similarity(v1, v2):
    dot_prod = np.dot(v1, v2)
    norm_v1 = np.linalg.norm(v1)
    norm_v2 = np.linalg.norm(v2)
    return dot_prod / (norm_v1 * norm_v2)

def calculate_euclidean_distance(v1, v2):
    # L2 Distance: lower means closer/more similar
    return np.linalg.norm(v1 - v2)

def calculate_dot_product(v1, v2):
    return np.dot(v1, v2)

def run_production_metric_simulation():
    print("=" * 70)
    print("STARTING REAL-WORLD RAG METRIC SIMULATION (2D SEMANTIC EMBEDDINGS)")
    print("=" * 70)

    # 1. Define Our Vectors [Security Concept Weight, Cloud Concept Weight]
    query_vector = np.array([2.0, 2.0])  # User: "Secure my infrastructure"
    
    # Doc 1: Short, perfectly aligned bulletin
    doc1_text = "Deploy firewalls to secure your infrastructure core immediately."
    doc1_vector = np.array([3.0, 3.0]) 
    
    # Doc 2: Massive document that talks endlessly about general cloud setups
    doc2_text = "Cloud configuration manual detailing instance sizes, regional setups, and VPC subnets..."
    doc2_vector = np.array([1.0, 14.0])

    print(f"Query Vector Coordinates: {query_vector}")
    print(f"Doc 1 Vector Coordinates: {doc1_vector} (Perfectly Aligned, Short)")
    print(f"Doc 2 Vector Coordinates: {doc2_vector} (Misaligned, Very Long/Verbose)\n")

    # 2. Evaluate using Cosine Similarity (Higher is Better)
    cos_1 = calculate_cosine_similarity(query_vector, doc1_vector)
    cos_2 = calculate_cosine_similarity(query_vector, doc2_vector)
    print(f"--- COSINE SIMILARITY SCORES (Target: Maximize) ---")
    print(f"Doc 1 Score: {cos_1:.4f} <--- WINNER (Perfect direction match)")
    print(f"Doc 2 Score: {cos_2:.4f}")

    # 3. Evaluate using Euclidean Distance / L2 (Lower is Better)
    l2_1 = calculate_euclidean_distance(query_vector, doc1_vector)
    l2_2 = calculate_euclidean_distance(query_vector, doc2_vector)
    print(f"\n--- EUCLIDEAN L2 DISTANCE SCORES (Target: Minimize) ---")
    print(f"Doc 1 Score: {l2_1:.4f} <--- WINNER (Geometrically closer)")
    print(f"Doc 2 Score: {l2_2:.4f}")

    # 4. Define Extreme Variant: Doc 3 is highly relevant but a massive 1000-page book
    doc3_text = "The Comprehensive Encyclopedia of Infrastructure Security Protocols..."
    doc3_vector = np.array([80.0, 80.0]) # Same direction as Doc 1, but huge magnitude
    
    print(f"\nIntroducing Doc 3 (Massive Encyclopedia): Coordinates: {doc3_vector}")
    
    l2_3 = calculate_euclidean_distance(query_vector, doc3_vector)
    cos_3 = calculate_cosine_similarity(query_vector, doc3_vector)
    dot_3 = calculate_dot_product(query_vector, doc3_vector)
    dot_1 = calculate_dot_product(query_vector, doc1_vector)

    print(f"\n--- THE DANGER OF UNNORMALIZED DOT PRODUCT & L2 ---")
    print(f"Unnormalized Dot Product - Short Doc 1: {dot_1:.4f}")
    print(f"Unnormalized Dot Product - Massive Doc 3: {dot_3:.4f} <--- Explodes due to book length!")
    print(f"Euclidean L2 Distance   - Massive Doc 3: {l2_3:.4f} <--- LOSES completely because it is far in space!")
    print(f"Cosine Similarity        - Massive Doc 3: {cos_3:.4f} <--- WINS (Still captures perfect directional meaning!)")

    # 5. Normalize Vectors to prove why AWS Bedrock utilizes Dot Product for high speed
    print(f"\n--- NORMALIZING VECTORS FOR ENTERPRISE DOT PRODUCT SPEED ---")
    q_norm = query_vector / np.linalg.norm(query_vector)
    d1_norm = doc1_vector / np.linalg.norm(doc1_vector)
    d3_norm = doc3_vector / np.linalg.norm(doc3_vector)

    print(f"Normalized Dot Product - Doc 1: {np.dot(q_norm, d1_norm):.4f}")
    print(f"Normalized Dot Product - Doc 3: {np.dot(q_norm, d3_norm):.4f} <--- Now identical to Cosine Similarity!")

if __name__ == "__main__":
    run_production_metric_simulation()