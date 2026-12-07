import os
import requests
import random
from dotenv import load_dotenv

load_dotenv()
PEXELS_API_KEY = os.environ.get("PEXELS_API_KEY")

def download_background_video(scenes, output_dir="output"):
    """
    Takes an array of scenes, loops through their queries, and downloads a unique
    video for each scene. Returns a list of video paths.
    """
    print("[Visuals] Fetching dynamic B-Roll for each scene...")
    
    headers = {"Authorization": PEXELS_API_KEY}
    os.makedirs(output_dir, exist_ok=True)
    
    video_paths = []
    
    for idx, scene in enumerate(scenes):
        query = scene["query"]
        print(f"[Visuals] Searching Pexels for Scene {idx + 1}: '{query}'...")
        
        url = f"https://api.pexels.com/videos/search?query={query}&per_page=15&orientation=portrait"
        
        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            data = response.json()
            
            videos = data.get("videos", [])
            if not videos:
                # Fallback
                url = f"https://api.pexels.com/videos/search?query=technology&per_page=5&orientation=portrait"
                response = requests.get(url, headers=headers)
                data = response.json()
                videos = data.get("videos", [])
                
            if not videos:
                raise Exception("No videos found.")
                
            video = random.choice(videos[:5])
            
            best_link = None
            for file in video.get("video_files", []):
                if file["quality"] == "hd":
                    best_link = file["link"]
                    break
            
            if not best_link:
                best_link = video["video_files"][0]["link"]
                
            video_data = requests.get(best_link)
            video_path = os.path.join(output_dir, f"scene_{idx}.mp4")
            
            with open(video_path, "wb") as f:
                f.write(video_data.content)
                
            video_paths.append(video_path)
            
        except Exception as e:
            print(f"[Visuals] Error for query '{query}': {e}")
            video_paths.append(None)
            
    print("[Visuals] All dynamic B-Roll downloaded successfully!")
    return video_paths
