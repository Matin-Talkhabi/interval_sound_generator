import wave
import struct
import math

sample_rate = 44100
volume = 0.5

def generate_silence(seconds):
    frames = int(sample_rate * seconds)
    return [0] * frames

def generate_beep(count, freq=1000, duration=0.15, pause=0.15):
    frames = []
    for _ in range(count):
        for i in range(int(sample_rate * duration)):
            value = int(volume * 32767 * math.sin(2 * math.pi * freq * i / sample_rate))
            frames.append(value)
        frames.extend([0] * int(sample_rate * pause))
    return frames

audio_frames = []

audio_frames += generate_silence(25)
audio_frames += generate_beep(1)

audio_frames += generate_silence(25)
audio_frames += generate_beep(2)

audio_frames += generate_silence(10)
audio_frames += generate_beep(3)

with wave.open("voice.wav", "w") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(sample_rate)
    
    for frame in audio_frames:
        wf.writeframes(struct.pack('<h', frame))

print("voice.wav generated successfully!")
