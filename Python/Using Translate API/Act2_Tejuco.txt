from googletrans import Translator
import time
from serpapi import GoogleSearch

translator = Translator()

enter = input("Please enter to translate: ")
time.sleep(2)

translated_text = translator.translate(enter, dest='en')
if enter != translated_text.text:
    print("English: ", translated_text.text)
    search = GoogleSearch({
        "engine": "google",
        "q": translated_text.text,
        "api_key": "07dacbc608ecdd3ead8e20f97f2038641cb0a1f039bceed8f53c42fb741b92ad"
    })
    searching = search.get_dictionary()
    results = searching.get("search_metadata").get("google_url")
    print("Google Search:", results)

else:
    translated_text = translator.translate(enter, dest='tl')
    print("Filipino: ", translated_text.text, "\n")
    search = GoogleSearch({
        "engine": "google",
        "q": translated_text.text,
        "api_key": "07dacbc608ecdd3ead8e20f97f2038641cb0a1f039bceed8f53c42fb741b92ad"
    })
    searching = search.get_dictionary()
    results = searching.get("search_metadata").get("google_url")
    print("Google Search:", results)
