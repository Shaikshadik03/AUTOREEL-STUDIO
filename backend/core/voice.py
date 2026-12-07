import os
import asyncio
import edge_tts

async def _generate_audio(text, output_audio):
    voice = "en-US-ChristopherNeural"
    communicate = edge_tts.Communicate(text, voice, rate="+15%")
    await communicate.save(output_audio)

def generate_voice(scenes, output_dir="output"):
    """
    Generates a separate MP3 for each scene to ensure 100% exact timing sync.
    """
    print("[Voice] Generating exact-sync audio for each scene...")
    
    os.makedirs(output_dir, exist_ok=True)
    audio_paths = []
    
    for idx, scene in enumerate(scenes):
        a_path = os.path.join(output_dir, f"scene_{idx}.mp3")
        if os.path.exists(a_path):
            os.remove(a_path)
        asyncio.run(_generate_audio(scene["text"], a_path))
        audio_paths.append(a_path)
        
    print("[Voice] Scene audio files generated!")
    return audio_paths
