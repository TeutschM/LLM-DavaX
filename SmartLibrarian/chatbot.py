import openai
import rag
from book_summaries_dict import get_summary_by_title
import pyttsx3
import speech_recognition as sr


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_summary_by_title",
            "description": "Return the full summary of a book given its title.",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "The title of the book."
                    }
                },
                "required": ["title"]
            }
        }
    }
]

def speak_text(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
        return None
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        return None

def get_rag_recommendation(collection, query):
    embedding = rag.get_embedding(query)
    results = collection.query(
        query_embeddings=[embedding],
        n_results=1
    )
    title = results['metadatas'][0][0]['title']
    summary = results['documents'][0][0]
    return title, summary

def gpt_recommendation(user_query, book_title, book_summary):
    prompt = (
        f"User Query: {user_query}\n"
        f"Recommend a book in a friendly, conversational way. "
        f"Book: {book_title}\nSummary: {book_summary}\n"
        f"Your answer: "
    )
    response = openai.chat.completions.create(
        model="gpt-4.1-nano",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content.strip()

def main():
    # Load book summaries and store in ChromaDB
    data = rag.load_summaries('book_summaries')
    collection = rag.store_in_chromadb(data)

    #voice_mode = input("Would you like to use voice input? (y/n): ").strip().lower() == 'y'

    print("Welcome to the Book Recommendation Chatbot!")
    print("Type 'exit' to quit.")
    while True:
    #    if voice_mode:
    #        user_query = recognize_speech()
    #        if user_query is None:
    #            continue
    #    else:
        user_query = input("\nWhat kind of book are you looking for? ")
        if user_query.lower() == 'exit':
            break

        # Get RAG recommendation
        book_title, book_summary = get_rag_recommendation(collection, user_query)

        # Get GPT recommendation
        recommendation = gpt_recommendation(user_query, book_title, book_summary)

        print("\n" + recommendation)

        full_summary = get_summary_by_title(book_title)
        print(f"\nRezumat complet pentru '{book_title}':\n{full_summary}")

        # Speak the recommendation
        tts_choice = input("\nWould you like to hear the recommendation? (y/n): ")
        if tts_choice.lower() == 'y':
            speak_text(recommendation + "\n" + full_summary)



if __name__ == "__main__":
    main()