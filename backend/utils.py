import json
import time
import concurrent.futures
from tqdm import tqdm
from openai import RateLimitError, APITimeoutError

def request_gpt(client, messages, model="gpt-4o-mini", temperature=0.5, response_format=None):
    try:
        response = client.chat.completions.create(
            model=model, messages=messages, temperature=temperature, response_format=response_format
        )
        return response.choices[0].message.content
    except (RateLimitError, APITimeoutError) as e:
        time.sleep(5)
        return request_gpt(client, messages, model, temperature, response_format)

def multithread_embeddings(client, texts):
    with tqdm(total=len(texts)) as pbar:
        executor = concurrent.futures.ThreadPoolExecutor(max_workers=50)
        futures = [executor.submit(get_embedding, client, text) for text in texts]
        for _ in concurrent.futures.as_completed(futures):
            pbar.update(1)
    concurrent.futures.wait(futures)
    return [future.result() for future in futures]

def get_embedding(client, text, model="text-embedding-3-small"):
    try:
        return client.embeddings.create(input=[text], model=model).data[0].embedding
    except Exception as e:
        print(e)
        return get_embedding(client, text, model)
