# Seedream 4.0 API 文档

## 接口信息

**POST** `https://ark.cn-beijing.volces.com/api/v3/images/generations`

本文介绍图片生成模型如 Seedream 4.0 的调用 API，包括输入输出参数，取值范围，注意事项等信息，供您使用接口时查阅字段含义。

## 不同模型支持的图片生成能力简介

### doubao-seedream-4.0

#### 生成组图（组图：基于您输入的内容，生成的一组内容关联的图片；需配置 sequential_image_generation 为 auto）

- **多图生组图**：根据您输入的 多张参考图片（2-10）+文本提示词 生成一组内容关联的图片（输入的参考图数量+最终生成的图片数量≤15张）
- **单图生组图**：根据您输入的 单张参考图片+文本提示词 生成一组内容关联的图片（最多生成14张图片）
- **文生组图**：根据您输入的 文本提示词 生成一组内容关联的图片（最多生成15张图片）

#### 生成单图（配置 sequential_image_generation 为 disabled）

- **多图生图**：根据您输入的 多张参考图片（2-10）+文本提示词 生成单张图片
- **单图生图**：根据您输入的 单张参考图片+文本提示词 生成单张图片
- **文生图**：根据您输入的 文本提示词 生成单张图片

### doubao-seedream-3.0-t2i

- **文生图**：根据您输入的 文本提示词 生成单张图片

### doubao-seededit-3.0-i2i

- **图生图**：根据您输入的 单张参考图片+文本提示词 生成单张图片

## 请求参数

### 请求体

| 参数名 | 类型 | 必选 | 描述 |
|--------|------|------|------|
| model | string | 是 | 模型ID |
| prompt | string | 是 | 建议不超过300个汉字或600个英文单词。字数过多信息容易分散，模型可能因此忽略细节，只关注重点，造成图片缺失部分元素 |
| image | string/array | 否 | 仅 doubao-seedream-4.0、doubao-seededit-3.0-i2i 支持该参数。输入的图片信息，支持 URL 或 Base64 编码 |
| size | string | 否 | 指定生成图像的尺寸信息 |
| seed | integer | 否 | 仅 doubao-seedream-3.0-t2i、doubao-seededit-3.0-i2i 支持该参数。随机数种子，用于控制模型生成内容的随机性 |
| sequential_image_generation | string | 否 | 控制是否关闭组图功能 |
| sequential_image_generation_options | object | 否 | 仅doubao-seedream-4.0支持该参数。组图功能的配置 |
| stream | Boolean | 否 | 控制是否开启流式输出模式 |
| guidance_scale | Float | 否 | 模型输出结果与prompt的一致程度，生成图像的自由度 |
| response_format | string | 否 | 指定生成图像的返回格式 |
| watermark | Boolean | 否 | 是否在生成的图片中添加水印 |
| optimize_prompt_options | object | 否 | 仅doubao-seedream-4.0支持该参数。提示词优化功能的配置 |

### 详细参数说明

#### image 参数

- **图片URL**：请确保图片URL可被访问
- **Base64编码**：请遵循此格式 `data:image/<图片格式>;base64,<Base64编码>`。注意 `<图片格式>` 需小写，如 `data:image/png;base64,<base64_image>`

**说明**：
- 传入图片需要满足以下条件：
  - 图片格式：jpeg、png
  - 宽高比（宽/高）范围：[1/3, 3]
  - 宽高长度（px） > 14
  - 大小：不超过 10MB
  - 总像素：不超过 6000×6000 px
  - doubao-seedream-4.0 最多支持传入 10 张参考图

#### size 参数

指定生成图像的尺寸信息，支持以下两种方式，不可混用：

- **方式1**：指定生成图像的分辨率，并在prompt中用自然语言描述 图片宽高比、图片形状或图片用途，最终由模型判断 生成图片的大小
  - 可选值：1K、2K、4K
- **方式2**：指定生成图像的宽高像素值
  - 默认值：2048x2048
  - 总像素取值范围：[1280x720, 4096x4096]
  - 宽高比取值范围：[1/16, 16]

**推荐的宽高像素值**：

| 宽高比 | 宽高像素值 |
|--------|------------|
| 1:1    | 2048x2048  |
| 4:3    | 2304x1728  |
| 3:4    | 1728x2304  |
| 16:9   | 2560x1440  |
| 9:16   | 1440x2560  |
| 3:2    | 2496x1664  |
| 2:3    | 1664x2496  |
| 21:9   | 3024x1296  |

#### sequential_image_generation 参数

控制是否关闭组图功能。组图：基于您输入的内容，生成的一组内容关联的图片。

- **auto**：自动判断模式，模型会根据用户提供的提示词自主判断是否返回组图以及组图包含的图片数量
- **disabled**：关闭组图功能，模型只会生成一张图

#### sequential_image_generation_options 参数

仅当 sequential_image_generation 为 auto 时生效。

- **max_images**：integer，默认值 15，取值范围 [1, 15]
  - 指定本次请求，最多可生成的图片数量
  - 实际可生成的图片数量，除受到 max_images 影响外，还受到输入的参考图数量影响。输入的参考图数量+最终生成的图片数量≤15张

#### optimize_prompt_options 参数

- **mode**：string，默认值 standard
  - **standard**：标准模式，生成内容的质量更高，耗时较长
  - **fast**：快速模式，生成内容的耗时更短，质量一般

## 响应参数

### 非流式响应参数

| 参数名 | 类型 | 描述 |
|--------|------|------|
| model | string | 本次请求使用的模型 ID （模型名称-版本） |
| created | integer | 本次请求创建时间的 Unix 时间戳（秒） |
| data | array | 输出图像的信息 |
| usage | object | 本次请求的用量信息 |
| error | object | 本次请求，如发生错误，对应的错误信息 |

### data 数组说明

doubao-seedream-4.0模型生成组图场景下，组图生成过程中某张图生成失败时：
- 若失败原因为审核不通过：仍会继续请求下一个图片生成任务，即不影响同请求内其他图片的生成流程
- 若失败原因为内部服务异常（500）：不会继续请求下一个图片生成任务

**可能类型**：

#### 图片信息 object

生成成功的图片信息。

- **url**：string，图片的 url 信息，当 response_format 指定为 url 时返回。该链接将在生成后 24 小时内失效，请务必及时保存图像
- **b64_json**：string，图片的 base64 信息，当 response_format 指定为 b64_json 时返回
- **size**：string，仅 doubao-seedream-4.0 支持该字段。图像的宽高像素值，格式<宽像素>x<高像素>，如 2048×2048

#### 错误信息 object

某张图片生成失败，错误信息。

- **error**：object，错误信息结构体
  - **code**：错误码
  - **message**：错误提示信息

### usage 对象

- **generated_images**：integer，模型成功生成的图片张数，不包含生成失败的图片。仅对成功生成图片按张数进行计费
- **output_tokens**：integer，模型生成的图片花费的 token 数量。计算逻辑为：计算 sum(图片长*图片宽)/256 ，然后取整
- **total_tokens**：integer，本次请求消耗的总 token 数量。当前不计算输入 token，故与 output_tokens 值一致

### error 对象

- **code**：string，错误码
- **message**：string，错误提示信息