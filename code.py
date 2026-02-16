import cv2
import pyttsx3
import speech_recognition as sr
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch
import warnings
warnings.filterwarnings("ignore", category=FutureWarning, module="huggingface_hub")
recognizer = sr.Recognizer()
engine = pyttsx3.init()
tokenizer = AutoTokenizer.from_pretrained("Microsoft/DialoGPT-medium", padding_side='left')
model = AutoModelForCausalLM.from_pretrained("Microsoft/DialoGPT-medium").to("cuda")
from ultralytics import YOLO
model_detection = YOLO("yolov5su.pt")  # Using the suggested updated YOLO model

def speak(text):
    """Robot's text-to-speech response."""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen for voice input from the user."""
    with sr.Microphone() as source:
        print("Listening for a question or command...")
        audio = recognizer.listen(source)
        try:
            return recognizer.recognize_google(audio)
        except sr.UnknownValueError:
            return "Could not understand audio"
        except sr.RequestError:
            return "Error in request"

def get_response(text):
    """Generate response using DialoGPT based on the user's question."""
    inputs = tokenizer.encode(text + tokenizer.eos_token, return_tensors="pt")
    response_ids = model.generate(
        inputs,
        max_length=50,
        do_sample=True,
        top_k=40,
        top_p=0.9,
        pad_token_id=tokenizer.eos_token_id,
    )
    response = tokenizer.decode(response_ids[:, inputs.shape[-1]:][0], skip_special_tokens=True)
    return response

def detect_and_interact():
    """Main function for object detection and interaction."""
    cap = cv2.VideoCapture(0)
    person_detected = False
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        results = model_detection(frame)
        detected_objects = [model_detection.names[int(det[5])] for det in results[0].boxes.data.tolist()]
        if "person" in detected_objects:
            if not person_detected:
                speak("Hello! How can I help you?")
                print("Gnanagamya: Hello! How can I help you?")
                person_detected = True
            user_input = listen()
            print(f"User asked: {user_input}")
            if "stop" in user_input.lower():
                speak("Goodbye!")
                break
            response = get_response(user_input)
            print(f"Gnanagamya says: {response}")  # Print Gnanagamya's response
            speak(response)
        else:
            if detected_objects:
                objects_detected = ', '.join(detected_objects)
                print(f"Gnanagamya sees: {objects_detected}")
                speak(f"Gnanagamya sees: {objects_detected}")
            person_detected = False  # Reset if no person is detected
        annotated_frame = results[0].plot() if hasattr(results[0], 'plot') else frame
        cv2.imshow("Object Detection", annotated_frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    detect_and_interact()

