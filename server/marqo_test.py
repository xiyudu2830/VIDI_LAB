#####################################################
### STEP 1. Setting UP
#####################################################

# 1. Sign Up to Marqo Cloud: https://cloud.marqo.ai/authentication/register/
# 2. Get a Marqo API Key: https://www.marqo.ai/blog/finding-my-marqo-api-key

#####################################################
### STEP 2. Create Marqo Client
#####################################################
from marqo import Client

# Replace this with your API Key
api_key = "HNXlLNydVIBLXk0Xau2cATwI9G2VP39a225mJCVcGKOFMjOXB3+plRIEfMrlHaEi"

# Set up the Client
mq = Client(
    "https://api.marqo.ai", 
    api_key=api_key
)

#####################################################
### STEP 3. Create a Marqo Index & Add Documents
#####################################################

# Name your index
index_name = 'text-search'

# # Index settings
# index_settings = {
#     "model":"hf/e5-base-v2",
#     "inferenceType":"marqo.CPU.large"
# }

# # Create the movie index
# mq.create_index(index_name, settings_dict=index_settings)

settings = {
    "treatUrlsAndPointersAsImages": True,
    "model": "jinaai/jina-embeddings-v3",
    "modelProperties": {
        "name": "hf-hub:jinaai/jina-embeddings-v3",
        "dimensions": 768,  
        "type": "jina_transformer",
    },
    "normalizeEmbeddings": True,
}

response = mq.create_index(
    "jina-embeddings-v3-index", settings_dict=settings
)


# Add documents (movie descriptions) to the index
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
    tensor_fields=["Description"],
)

#####################################################
### STEP 4. Search with Marqo
#####################################################

# Perform a search query on the index
results = mq.index(index_name).search(
    q="Which movie is about space exploration?"
)

# Print the search results
for result in results['hits']:
    print(f"Title: {result['Title']}, Description: {result['Description']}. Score: {result['_score']}")
