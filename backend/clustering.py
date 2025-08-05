import numpy as np
import statistics
from collections import defaultdict
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics.pairwise import cosine_distances
from utils import request_gpt, multithread_embeddings

def radial_dr(texts, openai_client):
    embeddings = multithread_embeddings(openai_client, texts)
    clusters = cluster(embeddings)
    cluster_topics = cluster_topic_assignments(openai_client, clusters, texts)

    all_angles = circular_dr(embeddings)
    cluster_angles = defaultdict(list)
    for cluster_label, angle in zip(clusters, all_angles):
        cluster_angles[cluster_label].append(angle)
    
    cluster_mean_angles = [
        (cluster_label, statistics.mean(angles))
        for cluster_label, angles in cluster_angles.items()
    ]
    cluster_orders = {cluster_label: i for i, (cluster_label, _) in enumerate(sorted(cluster_mean_angles, key=lambda x: x[1]))}
    
    return clusters, cluster_orders, cluster_topics, all_angles

def cluster(X):
    if len(X) == 1:
        return [0]
    X = np.array(X)
    clustering = AgglomerativeClustering(
        n_clusters=None, distance_threshold=0.5, metric="cosine", linkage="average"
    ).fit(X)
    return list(clustering.labels_)

def cluster_topic_assignments(client, clusters, texts):
    cluster_texts = defaultdict(list)
    for cluster, text in zip(clusters, texts):
        cluster_texts[cluster].append(text)

    prompts = []
    cluster_list = []
    for cluster, texts in cluster_texts.items():
        messages, response_format, extract_response_func = topic_assignment_prompt_factory(texts)
        prompts.append(messages)
        cluster_list.append(cluster)
    
    responses = [request_gpt(client, p, response_format="json") for p in prompts]
    cluster_topics = {cluster: json.loads(response)["topic"] for cluster, response in zip(cluster_list, responses)}
    return cluster_topics

def topic_assignment_prompt_factory(texts):
    messages = [
        {
            "role": "system",
            "content": "You are a topic assignment system. The user will provide a list of texts. Assign a simple noun-phrase as the topic.",
        },
        {"role": "user", "content": "\n".join(texts)},
    ]
    return messages, "json", lambda response: json.loads(response)["topic"]

def circular_dr(X):
    D = cosine_distances(X)
    return optimize_positions(D)

def optimize_positions(D):
    n = D.shape[0]
    D = (D - np.min(D)) / (np.max(D) - np.min(D))
    initial_theta = np.random.uniform(0, 2 * np.pi, n)
    result = minimize(lambda theta: objective(theta, D), initial_theta, method="L-BFGS-B", bounds=[(0, 2 * np.pi)] * n)
    if not result.success:
        raise ValueError("Optimization failed: " + result.message)
    return result.x

def objective(theta, D):
    n = len(theta)
    d = 1 - np.cos(np.minimum(np.abs(theta[:, None] - theta[None, :]), 2 * np.pi - np.abs(theta[:, None] - theta[None, :])))
    mask = np.triu(np.ones((n, n)), k=1).astype(bool)
    return np.sum((d[mask] - 2 * D[mask]) ** 2)
