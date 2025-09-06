import os
from apify_client import ApifyClient
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
api_key = os.getenv("APIFY_API_TOKEN")

# Initialize the ApifyClient with your API key
client = ApifyClient(api_key)

# Prepare the Actor input
run_input = {
    "directUrls": ["https://www.instagram.com/username/"],  # Profile link
    "resultsType": "posts",   # We only want posts
    "resultsLimit": 10,       # Number of posts to scrape
}

# Run the Actor and wait for it to finish
run = client.actor("apify/instagram-scraper").call(run_input=run_input)

# Fetch and print only captions
print("💾 Captions from posts:")
i = 1
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    if "caption" in item:
        print(f"{i}. {item['caption']}")
        i += 1
