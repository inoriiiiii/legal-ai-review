from openai import OpenAI


import os
from openai import OpenAI


client = OpenAI(
    api_key="EMPTY",
    base_url=os.getenv(
        "MODEL_URL",
        "http://localhost:8000/v1"
    )
)

def review_contract(contract):

    prompt = f"""
你是一名中国合同法律审查AI助手。

请审查下面合同。

要求：

只输出：

风险等级：
风险问题：
修改建议：

不要输出思考过程。

合同：

{contract}

"""

    response = client.chat.completions.create(
        model="LegalOne-4B",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],
        temperature=0.2,
max_tokens=800)

    return response.choices[0].message.content
