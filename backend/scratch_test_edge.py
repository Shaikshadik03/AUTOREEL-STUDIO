import asyncio
import edge_tts

async def test():
    communicate = edge_tts.Communicate("Hello world this is a test", "en-US-GuyNeural", rate="+15%")
    async for chunk in communicate.stream():
        print(chunk["type"])

asyncio.run(test())
