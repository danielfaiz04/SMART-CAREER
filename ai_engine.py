from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd
from models import Job

def get_job_matches(query, jobs):
    """
    Finds the best matching jobs for a given query using TF-IDF and Cosine Similarity.
    
    Args:
        query (str): The user's search query (skills, interests, etc.).
        jobs (list): List of Job objects from the database.
        
    Returns:
        list: List of dictionaries containing job details and match score.
    """
    if not jobs:
        return []

    # 1. Prepare Data
    # specific fields are combined to create a "content" string for each job
    job_contents = [f"{job.title} {job.skills} {job.description} {job.location}" for job in jobs]
    
    # Add the query to the corpus to vectorize it in the same space
    corpus = [query] + job_contents
    
    # 2. Vectorization (TF-IDF)
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(corpus)
    
    # 3. Calculate Cosine Similarity
    # The first vector (index 0) is our query
    query_vector = tfidf_matrix[0:1]
    
    # The rest are job vectors
    job_vectors = tfidf_matrix[1:]
    
    # Calculate similarity between query and all jobs
    cosine_sim = cosine_similarity(query_vector, job_vectors).flatten()
    
    # 4. Rank and Return Results
    results = []
    for i, score in enumerate(cosine_sim):
        if score > 0.05: # Filter out completely irrelevant results
            job_data = jobs[i].to_dict()
            job_data['match_score'] = round(score * 100, 1) # Convert to percentage
            results.append(job_data)
            
    # Sort by score descending
    results.sort(key=lambda x: x['match_score'], reverse=True)
    
    return results
