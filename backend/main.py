import os
from core.scout import get_trending_news
from core.writer import generate_script
from core.voice import generate_voice
from core.visuals import download_background_video
from core.editor import render_final_video

def run_pipeline():
    print("==========================================")
    print("[START] STARTING AUTOREEL V2 (DYNAMIC AI)")
    print("==========================================\n")
    
    # Step 1: Scout
    news_topic = get_trending_news()
    print("-" * 40)
    
    # Step 2: Writer (Returns Scenes Array)
    scenes = generate_script(news_topic)
    print("-" * 40)
    
    # Step 3: Voice (Generates MP3 for EACH scene)
    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(base_dir, "output")
    os.makedirs(output_dir, exist_ok=True)
    audio_paths = generate_voice(scenes, output_dir=output_dir)
    print("-" * 40)
    
    # Step 4: Visuals (Downloads Multiple Clips)
    video_paths = download_background_video(scenes, output_dir=output_dir)
    print("-" * 40)
    
    # Step 5: Edit & Render
    final_output = os.path.join(output_dir, "final_reel_v2.mp4")
    render_final_video(video_paths, audio_paths, scenes, output_path=final_output)
    
    print("\n==========================================")
    print(f"[SUCCESS] V2 PIPELINE FINISHED! Video saved to: {final_output}")
    print("==========================================")

if __name__ == "__main__":
    run_pipeline()
