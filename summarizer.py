from openai import OpenAI

client = OpenAI()

def llm_summarize(data):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": f"Summarize this data in 2-3 lines:\n{data}"
            }
        ]
    )
    return response.choices[0].message.content