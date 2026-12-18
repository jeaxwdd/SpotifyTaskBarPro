"""
Shazam Audio Identification Helper Script
Spawned on-demand by Spotify Mini Bar so that heavy audio and AI libraries
(shazamio, pyaudiowpatch, aiohttp, etc.) do NOT stay resident in Spotify Mini Bar's process RAM.
Once identification completes, this process prints JSON and exits, freeing 100% of its memory.

Protocol (stdout, one JSON object per line):
  {"status": "..."}                       progress updates (any number)
  {"success": bool, "title": ..., "artist": ...}   final result (exactly one, last)
"""

import sys
import io
import wave
import json
import array
import asyncio

ATTEMPTS = (5.0, 6.0)   # seconds of audio per try; second try only if the first finds nothing
SILENCE_PEAK = 80       # int16 peak below this = nothing is playing


def emit(obj):
    # Raw UTF-8 bytes: safe for Turkish / Unicode titles regardless of console code page
    sys.stdout.buffer.write((json.dumps(obj, ensure_ascii=False) + "\n").encode("utf-8"))
    sys.stdout.buffer.flush()


def record_loopback_audio(duration_sec):
    """Records what the speakers are playing (WASAPI loopback). Returns (wav_bytes, is_silent)."""
    import pyaudiowpatch as pyaudio
    p = pyaudio.PyAudio()
    try:
        wasapi_info = p.get_host_api_info_by_type(pyaudio.paWASAPI)
        speakers = p.get_device_info_by_index(wasapi_info['defaultOutputDevice'])
        if not speakers['isLoopbackDevice']:
            for loopback in p.get_loopback_device_info_generator():
                if speakers['name'] in loopback['name']:
                    speakers = loopback
                    break

        channels = speakers['maxInputChannels']
        rate = int(speakers['defaultSampleRate'])
        stream = p.open(
            format=pyaudio.paInt16,
            channels=channels,
            rate=rate,
            input=True,
            input_device_index=speakers['index'],
            frames_per_buffer=1024
        )
        frames = [stream.read(1024, exception_on_overflow=False)
                  for _ in range(int(rate / 1024 * duration_sec))]
        stream.stop_stream()
        stream.close()

        pcm = b''.join(frames)
        samples = array.array('h', pcm)
        is_silent = not samples or (max(samples) < SILENCE_PEAK and min(samples) > -SILENCE_PEAK)

        wav_io = io.BytesIO()
        with wave.open(wav_io, 'wb') as wf:
            wf.setnchannels(channels)
            wf.setsampwidth(p.get_sample_size(pyaudio.paInt16))
            wf.setframerate(rate)
            wf.writeframes(pcm)
        return wav_io.getvalue(), is_silent
    finally:
        p.terminate()


async def identify():
    from shazamio import Shazam
    shazam = Shazam()
    try:
        for i, seconds in enumerate(ATTEMPTS):
            emit({"status": "Listening..." if i == 0 else "Listening a bit longer..."})
            wav_bytes, silent = await asyncio.to_thread(record_loopback_audio, seconds)
            if silent:
                return {'success': False, 'title': 'No Audio Playing', 'artist': 'Play something, then try again'}
            emit({"status": "Identifying..."})
            try:
                res = await shazam.recognize(wav_bytes)
            except Exception:
                res = None
            track = res.get('track') if res else None
            if track:
                return {
                    'success': True,
                    'title': track.get('title', 'Unknown Track'),
                    'artist': track.get('subtitle', 'Unknown Artist')
                }
    finally:
        close = getattr(shazam, 'close', None)  # newer shazamio: close the aiohttp session cleanly
        if close:
            await close()
    return {'success': False, 'title': 'Track Not Found', 'artist': 'No match for this audio'}


def main():
    try:
        out = asyncio.run(identify())
    except Exception as e:
        out = {'success': False, 'title': 'Recognition Error', 'artist': str(e)[:40]}
    emit(out)


if __name__ == '__main__':
    main()
