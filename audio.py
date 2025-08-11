import os
import cv2
import speech_recognition as sr
import time

# Function to recognize speech and convert it to text
def recognize_speech():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Speak any word that you want to convert to sign language:")
        audio = recognizer.listen(source)
        print("Listening...")

    try:
        text = recognizer.recognize_google(audio)
        print(f"Recognized text: {text}")
        return text.lower()
    except sr.UnknownValueError:
        print("Could not understand audio")
        return None
    except sr.RequestError:
        print("Could not request results; check your network connection")
        return None

# Function to convert text to sign language images
def text_to_sign_language(text):
    output_frames = []

    for word in text.split():
        for letter in word:
            letter_image_path = f"C:\\signs/{letter.upper()}.png"
            if os.path.exists(letter_image_path):
                image = cv2.imread(letter_image_path)
                output_frames.append(image)
            else:
                return None

        # Adding a pause of 3 seconds for each space
        output_frames.append(None)  # Adding None for space

    return output_frames

# Function to trigger the feature in the backend
def run_feature(feature_name):
    if feature_name == "Audio to Sign":
        text = recognize_speech()
        if text is None:
            print("Sorry! This system did not understand your input.")
            text = "NONE"

        frames = text_to_sign_language(text)

        if frames is None:
            print("Sorry! This system accepts only alphabets and can't be converted to sign language.")
        else:
            for frame in frames:
                if frame is not None:
                    cv2.imshow("Sign Language", frame)
                    cv2.waitKey(1000)  # Display each frame for 1 second
                else:
                    cv2.waitKey(3000)  # Pause for 3 seconds when encountering a space
    else:
        print(f"Running {feature_name} feature in the backend.")

# Run the feature directly without any window
run_feature("Audio to Sign")
