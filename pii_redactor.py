from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine

# 1. Setup Engines
analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()

def secure_prompt(text):
    print(f"Original: {text}")
    
    # 2. Analyze (Detect Entities)
    results = analyzer.analyze(text=text, entities=["PERSON", "PHONE_NUMBER", "EMAIL_ADDRESS", "CREDIT_CARD"], language='en')
    
    # 3. Anonymize (Replace with placeholders)
    anonymized_result = anonymizer.anonymize(
        text=text,
        analyzer_results=results
    )
    
    clean_text = anonymized_result.text
    print(f"Sanitized: {clean_text}")
    return clean_text

# Usage
user_input = "My name is Parth and my number is 555-0199. Call me."
safe_input = secure_prompt(user_input)
# Output: "My name is <PERSON> and my number is <PHONE_NUMBER>. Call me."