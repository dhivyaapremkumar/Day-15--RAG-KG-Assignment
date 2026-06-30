import requests
from bs4 import BeautifulSoup
import json

def load_tn_agricultural_schemes(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    print(f"Fetching data from: {url}...")
    response = requests.get(url, headers=headers, verify=True)
    
    if response.status_code != 200:
        raise Exception(f"Failed to load page. Status code: {response.status_code}")
        
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Target the primary container holding the schemes list
    # (Adjust classes based on exact page DOM inspection if needed)
    schemes_data = []
    
    # Assuming a tabular format or list layout typical of tn.gov.in
    tables = soup.find_all('table')
    
    if tables:
        # Process tabular scheme structures if present
        for table in tables:
            rows = table.find_all('tr')
            for row in rows[1:]: # Skip header
                cols = row.find_all('td')
                if len(cols) >= 2:
                    scheme_name = cols[1].text.strip()
                    description = cols[2].text.strip() if len(cols) > 2 else ""
                    schemes_data.append({
                        "source_url": url,
                        "title": scheme_name,
                        "raw_content": description
                    })
    else:
        # Fallback if content is structured inside divs/lists
        main_content = soup.find(id='content') or soup.find(class_='main-content')
        if main_content:
            schemes_data.append({
                "source_url": url,
                "title": "TN Agricultural Schemes Raw Dump",
                "raw_content": main_content.text.strip()
            })
            
    return schemes_data

# URL provided in your assignment
target_url = "https://www.tn.gov.in/scheme_list.php?dep_id=Mg=="
try:
    extracted_docs = load_tn_agricultural_schemes(target_url)
    print(f"Successfully loaded {len(extracted_docs)} entries.")
    
    # Save raw layout data to a JSON document cache
    with open("raw_schemes.json", "w", encoding="utf-8") as f:
        json.dump(extracted_docs, f, indent=4, ensure_ascii=False)
    print("Saved raw content to raw_schemes.json")
    
except Exception as e:
    print(f"An error occurred: {e}")