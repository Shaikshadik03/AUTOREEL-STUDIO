import os
import re
import string
import numpy as np
from PIL import Image, ImageDraw, ImageFont

if not hasattr(Image, 'ANTIALIAS'):
    Image.ANTIALIAS = Image.LANCZOS

from moviepy.editor import VideoFileClip, AudioFileClip, ImageClip, CompositeVideoClip, concatenate_videoclips
from moviepy.video.fx.all import loop

def create_text_image(text, video_size):
    w, h = video_size
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    font_path = "C:/Windows/Fonts/impact.ttf"
    try:
        font_size = int(w * 0.1) 
        font = ImageFont.truetype(font_path, font_size)
    except:
        font = ImageFont.load_default()
        
    text_bbox = draw.textbbox((0, 0), text, font=font)
    tw = text_bbox[2] - text_bbox[0]
    th = text_bbox[3] - text_bbox[1]
    
    x = (w - tw) / 2
    y = (h - th) / 2
    
    outline_color = "black"
    draw.text((x-2, y-2), text, font=font, fill=outline_color)
    draw.text((x+2, y-2), text, font=font, fill=outline_color)
    draw.text((x-2, y+2), text, font=font, fill=outline_color)
    draw.text((x+2, y+2), text, font=font, fill=outline_color)
    draw.text((x, y), text, font=font, fill="yellow")
    return np.array(img)

def render_final_video(video_paths, audio_paths, scenes, output_path="output/final_reel_v2.mp4"):
    print("[Editor] Starting V2 dynamic render process (Exact Sync Mode)...")
    
    processed_clips = []
    
    for i, v_path in enumerate(video_paths):
        if not v_path:
            continue
            
        a_path = audio_paths[i]
        audio_clip = AudioFileClip(a_path)
        duration = audio_clip.duration
        
        clip = VideoFileClip(v_path)
        
        # Format vertical
        w, h = clip.size
        if w > h:
            target_w = int(h * 9 / 16)
            clip = clip.crop(x_center=w/2, width=target_w)
            
        clip = clip.resize(newsize=(1080, 1920))
        
        if clip.duration < duration:
            clip = loop(clip, duration=duration)
        else:
            clip = clip.subclip(0, duration)
            
        clip = clip.set_audio(audio_clip)
        
        # Add approximated word-by-word captions
        words = scenes[i]["text"].split()
        word_duration = duration / len(words)
        
        subtitle_clips = []
        for w_idx, word in enumerate(words):
            clean_word = word.translate(str.maketrans('', '', string.punctuation)).upper()
            if not clean_word:
                continue
            img_array = create_text_image(clean_word, (1080, 1920))
            txt_clip = ImageClip(img_array).set_start(w_idx * word_duration).set_end((w_idx + 1) * word_duration)
            subtitle_clips.append(txt_clip)
            
        scene_composite = CompositeVideoClip([clip] + subtitle_clips)
        processed_clips.append(scene_composite)
        
    print("[Editor] Stitching dynamic scenes together...")
    final_video = concatenate_videoclips(processed_clips, method="compose")
    
    print(f"[Editor] Writing final dynamic video to {output_path}...")
    final_video.write_videofile(
        output_path, 
        fps=30, 
        codec="libx264", 
        audio_codec="aac",
        threads=4,
        preset="ultrafast"
    )
    
    print("[Editor] Render Complete!")
    return output_path
