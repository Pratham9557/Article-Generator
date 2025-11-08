import os
import csv
from openai import OpenAI

def generate_article(topic):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("API key not found. Set OPENAI_API_KEY environment variable.")
    
    client = OpenAI(api_key=api_key, base_url="https://api.perplexity.ai")
    
    prompt = f"Write a detailed article on the topic: {topic}"
    response = client.chat.completions.create(
        model="sonar-pro",
        messages=[{"role": "user", "content": prompt}]
    )
    
    article = response.choices[0].message.content
    return article

def get_output_filename():
    filename = input("Enter the output CSV filename: ").strip()
    if not filename.lower().endswith(".csv"):
        filename += ".csv"
    return filename

def save_article_to_csv(topic, article, filename):
    with open(filename, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([topic, article])
    print(f"Article saved to {filename}")

if __name__ == "__main__":
    topic = input("Enter the topic: ")
    filename = get_output_filename()
    print("Generating article...\n")
    article_text = generate_article(topic)
    print(article_text)
    save_article_to_csv(topic, article_text, filename)
