import os
import json
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def generate_script(news_topic):
    """
    Returns a JSON array of scenes.
    Each scene has "text" (spoken words) and "query" (Pexels search query).
    """
    print(f"[Writer] Generating dynamic scene script for: {news_topic['title']}...")
    
    prompt = f"""
    You are a viral TikTok and Instagram Reels scriptwriter and director.
    Take the following news topic and write a fast-paced 60-second script.
    
    News Title: {news_topic['title']}
    News Summary: {news_topic['summary']}
    
    You must break the script down into 3 to 5 "Scenes". 
    For each scene, provide the spoken text AND a 2-3 word visual search query for the background video (e.g. "robot typing", "hacker screen", "matrix code").
    
    OUTPUT FORMAT: You must output ONLY a raw JSON array. Do not include markdown blocks (like ```json). Just the raw JSON.
    Example:
    [
      {{"text": "ChatGPT just released a massive update.", "query": "robot typing"}},
      {{"text": "It can now see your screen in real time.", "query": "hacker screen"}},
      {{"text": "Follow for more AI news.", "query": "technology abstract"}}
    ]
    """
    
    try:
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.1-8b-instant",
            temperature=0.7,
            max_tokens=500
        )
        
        content = response.choices[0].message.content.strip()
        # Clean up any potential markdown formatting Groq might include
        content = re.sub(r'```json\n?', '', content)
        content = re.sub(r'```\n?', '', content)
        
        scenes = json.loads(content)
        
        # Ensure we have clean data
        clean_scenes = []
        for s in scenes:
            # Remove punctuation for word matching later
            clean_text = s['text'].replace('\n', ' ').strip()
            clean_scenes.append({
                "text": clean_text,
                "query": s['query']
            })
            
        print(f"[Writer] Successfully generated {len(clean_scenes)} scenes!")
        return clean_scenes
    except Exception as e:
        print(f"[Writer] Error parsing Groq JSON: {e}")
        # Fallback scene array
        return [
            {"text": "This new AI is absolutely crazy.", "query": "artificial intelligence"},
            {"text": "We just found out about a massive update that will change how you code forever.", "query": "matrix code"},
            {"text": "Make sure to follow for more AI news.", "query": "technology abstract"}
        ]

if __name__ == "__main__":
    test_topic = {"title": "Test News", "summary": "Test Summary"}
    print(generate_script(test_topic))
