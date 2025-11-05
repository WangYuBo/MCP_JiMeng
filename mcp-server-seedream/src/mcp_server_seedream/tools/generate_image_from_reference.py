from pydantic import BaseModel, Field
from typing import Literal, Optional
from mcp_server_seedream.utils.api_client import make_api_request
from mcp_server_seedream.utils.formatters import format_response

# 从主模块导入 mcp 实例
from mcp_server_seedream.server import mcp

class GenerateImageFromReferenceInput(BaseModel):
    prompt: str = Field(..., description="文本描述，用于指导图像生成。建议不超过300个汉字或600个英文单词。", min_length=1, max_length=300)
    image: str = Field(..., description="参考图像的 Base64 编码字符串。")
    size: str = Field(default="2K", description="图像尺寸，支持 1K、2K、4K。")
    response_format: Literal["url", "b64_json"] = Field(default="url", description="返回格式，支持 url 或 b64_json。")
    watermark: bool = Field(default=True, description="是否添加水印。")
    sequential_image_generation: Literal["auto", "disabled"] = Field(default="disabled", description="是否开启组图功能：auto-自动判断，disabled-关闭组图。")
    max_images: Optional[int] = Field(default=None, ge=1, le=15, description="组图模式下最多生成的图片数量，仅当 sequential_image_generation 为 auto 时生效。")
    optimize_prompt_mode: Literal["standard", "fast"] = Field(default="standard", description="提示词优化模式：standard-标准模式质量高，fast-快速模式耗时短。")
    stream: bool = Field(default=False, description="是否开启流式输出模式。")

@mcp.tool(
    annotations={
        "readOnlyHint": True,
        "idempotentHint": True,
        "openWorldHint": True
    }
)
async def generate_image_from_reference(input: GenerateImageFromReferenceInput) -> str:
    """
    根据参考图像和文本描述生成新图像。

    Args:
        input (GenerateImageFromReferenceInput): 工具输入参数。

    Returns:
        str: 生成图像的 URL。
    """
    try:
        # 构建请求数据
        request_data = {
            "model": "doubao-seedream-4.0",
            "prompt": input.prompt,
            "image": input.image,
            "size": input.size,
            "response_format": input.response_format,
            "watermark": input.watermark,
            "sequential_image_generation": input.sequential_image_generation,
            "stream": input.stream,
            "optimize_prompt_options": {
                "mode": input.optimize_prompt_mode
            }
        }
        
        # 如果启用了组图功能并且指定了最大图片数量
        if input.sequential_image_generation == "auto" and input.max_images:
            request_data["sequential_image_generation_options"] = {
                "max_images": input.max_images
            }

        # 调用共享的 API 客户端
        response = await make_api_request(
            endpoint="images/generations",
            method="POST",
            data=request_data
        )

        # 格式化响应
        return format_response(response, format="json", detail="concise")

    except Exception as e:
        raise RuntimeError(f"调用 Seedream API 时发生错误: {str(e)}")