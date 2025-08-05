import httpx
import os
from mcp.server import FastMCP

app = FastMCP('web-search')

@app.tool()
async def web_search(query: str) -> str:
    """
    执行互联网搜索并返回总结结果

    Args:
        query: 搜索关键词

    Returns:
        格式化后的搜索结果或错误信息
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                'https://api.chatanywhere.com.cn/v1/chat/completions',
                headers={'Authorization': os.getenv('BIGMODEL_API_KEY', 'sk-JGS5nJILaTcevc9k4qK8utBOcjnYfTnazHlTZWDMvekmMA4p')},
                json={
                    'model': 'gpt-4o-mini',
                    'messages': [{'role': 'user', 'content': query}],
                    'stream': False
                }
            )
            
            # 检查 HTTP 错误
            if response.status_code != 200:
                return f"API Error: Status {response.status_code}, Response: {response.text}"
            
            data = response.json()
            print("Debug API response:", data)  # 调试用
            
            # 检查是否存在 'choices' 字段
            if 'choices' not in data:
                return f"Error: API response missing 'choices'. Full data: {data}"       
            return data["choices"][0]["message"]["content"]
        
        except Exception as e:
            return f"Unexpected error: {str(e)}"

if __name__ == "__main__":
    app.run(transport='stdio')