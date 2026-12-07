import os
from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

# Import our core V2 modules
from core.scout import get_trending_news
from core.writer import generate_script
from core.voice import generate_voice
from core.visuals import download_background_video
from core.editor import render_final_video

from fastapi.staticfiles import StaticFiles

app = FastAPI(title="AutoReel Studio API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("output", exist_ok=True)
app.mount("/videos", StaticFiles(directory="output"), name="videos")

class GenerateRequest(BaseModel):
    topic: str = None # If None, we auto-scout

class GenerateResponse(BaseModel):
    status: str
    message: str
    video_url: str = None

def run_pipeline_task(topic: str):
    print("Starting background video generation...")
    if topic:
        news_topic = {"title": topic, "summary": "Custom user topic"}
    else:
        news_topic = get_trending_news()
        
    scenes = generate_script(news_topic)
    audio_paths = generate_voice(scenes, output_dir="output")
    video_paths = download_background_video(scenes, output_dir="output")
    
    final_output = os.path.join("output", "final_reel_v2.mp4")
    render_final_video(video_paths, audio_paths, scenes, output_path=final_output)
    print(f"Finished! Video saved to {final_output}")

@app.post("/api/generate", response_model=GenerateResponse)
async def generate_video(req: GenerateRequest, background_tasks: BackgroundTasks):
    background_tasks.add_task(run_pipeline_task, req.topic)
    return GenerateResponse(
        status="processing", 
        message="Video is generating in the background. Check backend logs.",
        video_url="/videos/final_reel_v2.mp4" 
    )

if __name__ == "__main__":
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)
