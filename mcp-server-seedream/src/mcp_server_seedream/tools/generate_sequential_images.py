from pydantic import BaseModel, Field
from typing import List, Literal
from mcp_server_seedream.utils.api_client import make_api_request
from mcp_server_seedream.utils.formatters import format_response

# 从主模块导入 mcp 实例
from mcp_server_seedream.server import mcp

class GenerateSequentialImagesInput(BaseModel):
    prompts: List[str] = Field(..., description="文本描述列表，用于生成一系列图像。建议每个描述不超过300个汉字或600个英文单词。", min_length=1, max_length=5)
    size: str = Field(default="2K", description="图像尺寸，支持 1K、2K、4K。")
    response_format: Literal["url", "b64_json"] = Field(default="url", description="返回格式，支持 url 或 b64_json。")
    watermark: bool = Field(default=True, description="是否添加水印。")
    optimize_prompt_mode: Literal["standard", "fast"] = Field(default="standard", description="提示词优化模式：standard-标准模式质量高，fast-快速模式耗时短。")
    stream: bool = Field(default=False, description="是否开启流式输出模式。")

@mcp.tool(
    annotations={
        "readOnlyHint": True,
        "idempotentHint": True,
        "openWorldHint": True
    }
)
async def generate_sequential_images(input: GenerateSequentialImagesInput) -> str:
    """
    根据一系列文本描述生成多个图像。

    Args:
        input (GenerateSequentialImagesInput): 工具输入参数。

    Returns:
        str: 生成图像的 URL 列表。
    """
    try:
        results = []
        for prompt in input.prompts:
            # 为每个提示调用 API
            request_data = {
                "model": "doubao-seedream-4.0",
                "prompt": prompt,
                "size": input.size,
                "response_format": input.response_format,
                "watermark": input.watermark,
                "stream": input.stream,
                "optimize_prompt_options": {
                    "mode": input.optimize_prompt_mode
                }
            }
            
            response = await make_api_request(
                endpoint="images/generations",
                method="POST",
                data=request_data
            )
            results.append(response)

        # 格式化响应
        return format_response(results, format="json", detail="concise")

    except Exception as e:
        raise RuntimeError(f"调用 Seedream API 时发生错误: {str(e)}")