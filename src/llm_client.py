import os
from mistralai import Mistral


def call_llm(prompt):
    api_key = os.getenv("MISTRAL_API_KEY")
    if not api_key:
        raise RuntimeError("MISTRAL_API_KEY not found in environment")
    
    client = Mistral(api_key=api_key)
    model = os.getenv("MISTRAL_MODEL", "mistral-small-latest")
    
    response = client.chat.complete(
        model=model,
        messages=[
            {
                "role": "system", 
                "content": "You are a precise JSON validator. Return only valid JSON, no markdown or additional text."
            },
            {
                "role": "user", 
                "content": prompt
            }
        ],
        temperature=0,
        response_format={"type": "json_object"}
    )
    
    return response.choices[0].message.content
