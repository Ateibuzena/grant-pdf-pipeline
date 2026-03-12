import openai

def classify_llm(text):
    prompt = f"""
    Clasifica esta subvención en una categoría:
    digitalización, innovación o empleo. 

    Texto: {text}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        massages=[{"role": "user", "content": prompt}]
    )

    result = response["choices"][0]["message"]["content"]
    return result