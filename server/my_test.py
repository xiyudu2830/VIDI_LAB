from sentence_transformers import SentenceTransformer
from marqo import Client



def get_query_embedding(query):
    return model.encode([query])

def search_movies(query):
    query_embedding = get_query_embedding(query).tolist()
    results = mq.index(index_name).search(vector=query_embedding, search_method="TENSOR")
    for result in results["hits"]:
        print(f"Title: {result['Title']}, Description: {result['Description']}. Score: {result['_score']}")

if __name__ == "__main__":
    model = SentenceTransformer("jinaai/jina-embeddings-v3", trust_remote_code=True)
    mq = Client("http://localhost:8882")
    index_name = "text-search"
    mq.create_index(index_name, model = "hf/e5-base-v2")
    mq.index(index_name).add_documents(
        [
            {
                "Title": "Inception",
                "Description": "A mind-bending thriller about dream invasion and manipulation.",
            },
            {
                "Title": "Shrek",
                "Description": "An ogre's peaceful life is disrupted by a horde of fairy tale characters who need his help.",
            },
            {
                "Title": "Interstellar",
                "Description": "A team of explorers travel through a wormhole in space to ensure humanity's survival.",
            },
            {
                "Title": "The Martian",
                "Description": "An astronaut becomes stranded on Mars and must find a way to survive.",
            },
        ],
        tensor_fields = ["Description"],
    )

    # user_query = "Which movie is about space exploration?"
    # search_movies(user_query)


#pydantic error
#marqo deosn't support outside model


