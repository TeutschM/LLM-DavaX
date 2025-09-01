# SmartLibrarian

SmartLibrarian is a Python-based chatbot that recommends books and provides summaries using Retrieval-Augmented Generation (RAG) and OpenAI's GPT models. It supports both text and voice interaction.

## Cerințe

- Python 3.10+
- Cheie API OpenAI (setată în variabila de mediu `OPENAI_API_KEY`)
- Microfon (opțional, pentru modul voce)

## Instalare

1. Clonează acest repository:
   ```bash
   git clone <adresa-ta-repo>
   cd SmartLibrarian
   ```
2. Instalează dependențele:
   ```bash
   pip install -r requirements.txt
   ```

## Build

Nu este necesar un build separat. Asigură-te doar că toate dependențele sunt instalate.

## Rulare

1. Asigură-te că ai fișierul `book_summaries` în directorul proiectului.
2. Rulează chatbot-ul:
   ```bash
   python chatbot.py
   ```
3. Urmează instrucțiunile din consolă pentru a primi recomandări de cărți.

## Modul voce (opțional) (COMMENTED)

- Pentru a folosi recunoașterea vocală, asigură-te că ai microfonul conectat și funcțional.
- Poți activa/dezactiva modul voce modificând codul (vezi comentariile din `chatbot.py`).

## Notă

- Pentru funcționarea corectă, ai nevoie de o cheie API OpenAI validă.
- Poți adăuga sau modifica rezumate de cărți în fișierul `book_summaries` sau în `book_summaries_dict.py`.

## Licență

Proiect demonstrativ pentru recomandări de cărți.

