import os
import io
import traceback
from google.cloud import speech_v1p1beta1 as speech

# --- Key ---
API_KEY_STRING = ""

def transcribe_file_to_console(audio_file_path):        
    
    client = speech.SpeechClient(client_options={"api_key": API_KEY_STRING})

    # Load the audio file into memory
    with io.open(audio_file_path, "rb") as audio_file:
        content = audio_file.read()
    
    audio = speech.RecognitionAudio(content=content)

    # Determine encoding based on file extension
    if audio_file_path.lower().endswith(".mp3"):
        encoding = speech.RecognitionConfig.AudioEncoding.MP3
        sample_rate_hertz = 16000 # MP3 usually doesn't require strict sample rate matching in API, but 16000 is safe default
    else:
        # Default to LINEAR16 for others, or let it fail with a clear error
        encoding = speech.RecognitionConfig.AudioEncoding.LINEAR16
        sample_rate_hertz = 44100

    # Configure the recognition request    
    config = speech.RecognitionConfig(
        encoding=encoding,
        sample_rate_hertz=sample_rate_hertz,
        language_code="en-US",
    )

    print(f"Sending audio for transcription: {audio_file_path}")
    
    try:
        # Perform the synchronous speech recognition
        response = client.recognize(config=config, audio=audio)
        
        print("Response Object:")
        print(response)

        # The result is stored in the 'results' list
        for result in response.results:
            # The first alternative is the most likely transcription
            print(f"Transcription: {result.alternatives[0].transcript}")
            print(f"Confidence: {result.alternatives[0].confidence}")
    except Exception:
        print("An error occurred:")
        traceback.print_exc()


transcribe_file_to_console("CommandIndianAccent.m4a")
transcribe_file_to_console("MyCommand.mp3")