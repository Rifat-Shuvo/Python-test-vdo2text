import moviepy as mp  # Modern import
import speech_recognition as sr 
import os

# 1. Define your paths clearly
video_path = r'D:\zpython\raj.mp4'
audio_path = "temp_audio.wav"  # Added this missing definition

print('Extracting audio. Please wait...')
try:
    # 2. Extract Audio
    video = mp.VideoFileClip(video_path)
    video.audio.write_audiofile(audio_path)

    recognizer = sr.Recognizer()

    # 3. Process Audio
    with sr.AudioFile(audio_path) as source:
        print('Processing audio for text...')
        audio_data = recognizer.record(source)
        
        # This is where the magic (and the errors) usually happen
        text = recognizer.recognize_google(audio_data)
        print('Transcription completed successfully!')

        # 4. Save to File
        text_file_path = "converted_text_file.txt"
        with open(text_file_path, 'w') as text_file:
            text_file.write(text)
            print(f'Text file saved to: {text_file_path}')

# These MUST be aligned with the 'try' above
except sr.UnknownValueError:
    print("Speech recognition could not understand the audio.")
except sr.RequestError as e:
    print(f"Could not request results; check your internet connection. Error: {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    # Optional: Clean up the audio file after we are done
    if os.path.exists(audio_path):
        os.remove(audio_path)