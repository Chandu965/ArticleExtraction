#!/usr/bin/env python
# coding: utf-8

# In[1]:


get_ipython().system('pip install requests beautifulsoup4 pandas nltk')



# In[2]:


import pandas as pd
import requests
from bs4 import BeautifulSoup
import os

# Load the Input.xlsx file
input_file_path = 'Input.xlsx'  # Path to your input file
input_data = pd.read_excel(input_file_path)

# Directory to save extracted text files
output_dir = 'D:\\DataSCience-Google\\Blackcoffer'  # Ensure proper escaping or use raw string
os.makedirs(output_dir, exist_ok=True)

def extract_article_text(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    try:
        print(f"Fetching URL: {url}")  # Debug line
        response = requests.get(url, headers=headers)
        print(f"Response Status Code: {response.status_code}")  # Debug line
        if response.status_code == 200:
            print("URL fetched successfully.")  # Debug line
            
            # Print a larger portion of the HTML content for inspection
            html_content = response.content
            print(html_content[:2000])  # Print the first 2000 bytes
            
            soup = BeautifulSoup(html_content, 'html.parser')
            
            # Extract the article title
            title_tag = soup.find('title')
            title = title_tag.get_text() if title_tag else "No Title"
            print(f"Title: {title}")  # Debug line
            
            # Extract content from the element with class 'td-ss-main-content'
            article_body = soup.find(class_='td-ss-main-content')
            if article_body:
                # Print the HTML of the found element for inspection
                print(f"Article body HTML: {article_body.prettify()}")
                article_text = ' '.join([para.get_text() for para in article_body.find_all('p')])
            else:
                print("Class 'td-ss-main-content' not found. Checking fallback method.")
                # Fallback: Extract text from all paragraph tags if no specific content is found
                paragraphs = soup.find_all('p')
                article_text = ' '.join([para.get_text() for para in paragraphs])
            
            print(f"Extracted Text: {article_text[:500]}")  # Debug line
            return title, article_text
        else:
            print(f"Failed to fetch URL, Status Code: {response.status_code}")  # Debug line
            return None, None
    except Exception as e:
        print(f"Error occurred while extracting {url}: {e}")
        return None, None

# Process each URL and save the extracted text
for _, row in input_data.iterrows():
    url_id = row['URL_ID']
    url = row['URL']
    
    print(f"Processing URL_ID: {url_id}, URL: {url}")  # Debug line
    title, article_text = extract_article_text(url)
    
    if article_text:
        # Save the article text in a file named according to the URL_ID
        file_path = os.path.join(output_dir, f"{url_id}.txt")
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(f"{title}\n\n{article_text}")
        
        print(f"Article {url_id} extracted and saved.")
    else:
        print(f"Failed to extract article {url_id}.")




# In[ ]:




