import json

def format_response(data, format: str = "json", detail: str = "concise") -> str:
    """
    格式化 API 响应数据。

    Args:
        data: 要格式化的数据。
        format (str): 输出格式，支持 "json" 或 "markdown"。
        detail (str): 详细程度，支持 "concise" 或 "detailed"。

    Returns:
        str: 格式化后的响应字符串。
    """
    if format == "json":
        if detail == "concise":
            # 简洁 JSON 格式
            if isinstance(data, list):
                return json.dumps([{
                    "url": item.get("data", [{}])[0].get("url") if isinstance(item, dict) else item,
                    "model": item.get("model") if isinstance(item, dict) else None
                } for item in data], ensure_ascii=False, indent=2)
            else:
                return json.dumps({
                    "url": data.get("data", [{}])[0].get("url"),
                    "model": data.get("model")
                }, ensure_ascii=False, indent=2)
        else:
            # 详细 JSON 格式
            return json.dumps(data, ensure_ascii=False, indent=2)
    
    elif format == "markdown":
        if detail == "concise":
            # 简洁 Markdown 格式
            if isinstance(data, list):
                urls = [item.get("data", [{}])[0].get("url") if isinstance(item, dict) else item for item in data]
                return "\n".join([f"![Generated Image]({url})" for url in urls if url])
            else:
                url = data.get("data", [{}])[0].get("url")
                return f"![Generated Image]({url})" if url else "No image URL found"
        else:
            # 详细 Markdown 格式
            return f"```json\n{json.dumps(data, ensure_ascii=False, indent=2)}\n```"
    
    else:
        raise ValueError(f"不支持的格式: {format}")