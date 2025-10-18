from serpapi import GoogleSearch

params = {
  "q": "Coffee",
  "location": "Austin, Texas, United States",
  "hl": "en",
  "gl": "us",
  "google_domain": "google.com",
  "api_key": "f3983c9f7890f9011abb6a26b78591f60895a218dbb8f066e645e2fe034ffcec"
}

search = GoogleSearch(params)
results = search.get_dict()