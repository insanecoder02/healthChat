import google.generativeai as genai

api_key = "AIzaSyCQj3K7K_V1sfbv_7HJPPk35lRwajU9cd4"

try:
    if not api_key:
        raise ValueError("API key not found. Please set the GOOGLE_API_KEY environment variable.")

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.0-flash')
    print("Gemini Prompt Tool is ready. Type 'exit' or 'quit' to end.")
    print("-" * 30)

    while True:
        prompt = input("Enter your prompt: ")

        if prompt.lower() in ['exit', 'quit']:
            print("Exiting the program. Goodbye!")
            break

        print("\nGenerating response...")

        try:
            response = model.generate_content(prompt)
            print("\nGemini's Response:")
            print(response.text)
            print("-" * 30)

        except Exception as e:
            print(f"\nAn error occurred while generating the response: {e}")
            print("-" * 30)

except ValueError as ve:
    print(f"Configuration Error: {ve}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
