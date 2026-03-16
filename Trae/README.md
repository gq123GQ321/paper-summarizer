# 论文总结批处理软件

一个功能强大的本地运行论文总结批处理软件，能够自动扫描并分析学术论文，生成结构化的详细综述。

## ✨ 功能特点

- **目录扫描**：递归扫描指定目录，智能识别PDF格式的学术论文
- **论文解析**：使用pdfplumber和PyPDF2准确提取论文全文、图表信息等
- **LLM分析**：支持阿里云百练和OpenAI API进行深度论文分析
- **结构化输出**：生成包含20个必填部分的完整综述
- **多种格式**：支持Markdown和JSON输出格式
- **批处理**：支持同时处理多篇论文，高效并行处理
- **日志记录**：完整的处理日志和错误追踪，便于问题排查
- **服务器部署**：支持服务器模式部署，解决IP白名单问题

## 📋 系统要求

- Python 3.8+
- API密钥（支持阿里云百练或OpenAI）
- 网络连接（用于API调用）

## 🚀 安装步骤

### 1. 克隆项目

```bash
git clone https://github.com/your-username/paper-summarizer.git
cd paper-summarizer
```

### 2. 安装依赖

根据您选择的API服务，安装相应的依赖：

#### 使用阿里云百练API（推荐）
```bash
pip install -r requirements_aliyun.txt
```

#### 使用OpenAI API
```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

- 复制 `.env.example` 为 `.env`
- 在 `.env` 文件中填入你的API密钥

```env
# 阿里云百练API配置
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=qwen-turbo
OPENAI_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1

# 或使用OpenAI API配置
# OPENAI_API_KEY=your_openai_api_key_here
# OPENAI_MODEL=gpt-4-turbo
# OPENAI_BASE_URL=https://api.openai.com/v1

# 输出配置
OUTPUT_FORMAT=markdown
OUTPUT_ENCODING=utf-8

# 处理配置
MAX_RETRIES=3
TIMEOUT=300

# 服务器配置
SERVER_MODE=False
SERVER_IP=
```

## 📖 使用方法

### 基本用法

#### 使用阿里云百练API
```bash
# 处理指定目录下的论文
python main_aliyun.py -i ./papers -o ./output

# 使用JSON格式输出
python main_aliyun.py -i ./papers -o ./output -f json

# 不递归扫描子目录
python main_aliyun.py -i ./papers -o ./output --no-recursive
```

#### 使用OpenAI API
```bash
# 处理指定目录下的论文
python main.py -i ./papers -o ./output

# 使用JSON格式输出
python main.py -i ./papers -o ./output -f json

# 不递归扫描子目录
python main.py -i ./papers -o ./output --no-recursive
```

### 命令行参数

| 参数 | 短参数 | 必需 | 说明 |
|------|--------|------|------|
| `--input` | `-i` | 是 | 输入目录路径，包含待处理的论文文件 |
| `--output` | `-o` | 是 | 输出目录路径，用于保存分析结果 |
| `--format` | `-f` | 否 | 输出格式，可选 `markdown` 或 `json`，默认为 `markdown` |
| `--no-recursive` | - | 否 | 不递归扫描子目录 |
| `--log-dir` | `-l` | 否 | 日志目录路径 (默认: logs) |
| `--verbose` | `-v` | 否 | 显示详细日志 |

## 📊 输出结构

每篇论文的综述包含以下20个必填部分：

1. **基本信息**：论文标题、作者、作者单位、发表年份、期刊/会议名称、DOI
2. **研究动机**：论文研究的背景和动机
3. **核心假设**：研究的核心假设和问题陈述
4. **研究设计**：研究的整体设计和方法论
5. **数据来源**：数据的获取方式和来源
6. **方法与技术**：使用的具体方法和技术
7. **分析流程**：数据分析的具体流程
8. **数据分析方法**：使用的数据分析方法
9. **核心发现**：研究的主要发现和结果
10. **实验结果**：具体的实验结果和分析
11. **辅助结果**：辅助性的研究结果
12. **结论**：研究的主要结论
13. **贡献**：论文的创新点和贡献
14. **关联性**：与现有研究的关联和对比
15. **亮点**：研究的亮点和优势
16. **图表信息**：论文中的图表信息和解读
17. **评价**：对研究的客观评价
18. **疑问**：研究中存在的问题和疑问
19. **启发**：研究带来的启示和应用
20. **参考文献**：重要的参考文献

## 🖥️ 服务器部署

详细的服务器部署指南请查看 `SERVER_GUIDE.md` 文件，包括：

- 服务器环境配置
- IP白名单设置
- 自动化部署脚本
- 定时任务配置

## 📁 项目结构

```
paper-summarizer/
├── main.py              # 主程序入口（OpenAI版本）
├── main_aliyun.py       # 主程序入口（阿里云版本）
├── scanner.py           # 目录扫描模块
├── parser.py            # PDF解析模块
├── analyzer.py          # LLM分析模块（OpenAI）
├── analyzer_aliyun.py   # LLM分析模块（阿里云）
├── exporter.py          # 结果导出模块
├── logger_config.py     # 日志配置模块

├── requirements.txt     # 依赖包列表（OpenAI）
├── requirements_aliyun.txt # 依赖包列表（阿里云）
├── .env.example         # 环境变量示例
├── README.md            # 项目说明文档
├── SERVER_GUIDE.md      # 服务器部署指南
├── LICENSE              # MIT许可证
└── .gitignore           # Git忽略文件
```

## 🔧 技术栈

- **Python 3.8+** - 核心编程语言
- **PyPDF2** - PDF文件处理
- **pdfplumber** - 高精度PDF内容提取
- **OpenAI** - 论文分析（可选）
- **DashScope** - 阿里云百练API（推荐）
- **python-dotenv** - 环境变量管理
- **tqdm** - 进度显示

## 📝 配置说明

### 环境变量配置

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `OPENAI_API_KEY` | API密钥 | - |
| `OPENAI_MODEL` | 模型名称 | `qwen-turbo` |
| `OPENAI_BASE_URL` | API基础URL | `https://dashscope.aliyuncs.com/compatible-mode/v1` |
| `OUTPUT_FORMAT` | 输出格式 | `markdown` |
| `MAX_RETRIES` | 最大重试次数 | `3` |
| `TIMEOUT` | 超时时间（秒） | `300` |
| `SERVER_MODE` | 服务器模式 | `False` |
| `SERVER_IP` | 服务器IP | - |

## 🚩 常见问题

### Q: 如何选择API服务？

A: 推荐使用阿里云百练API，国内访问速度更快，稳定性更好。

### Q: 处理大量论文时速度慢怎么办？

A:
- 分批处理
- 提高服务器配置
- 优化网络连接

### Q: 论文解析失败怎么办？

A:
- 检查PDF文件是否损坏
- 尝试使用不同的PDF解析工具
- 确保PDF没有密码保护

### Q: API调用失败怎么办？

A:
- 检查API密钥是否正确
- 检查网络连接
- 查看日志文件中的详细错误信息

## 🌟 贡献指南

欢迎贡献代码、报告问题或提出建议！

### 贡献步骤

1. Fork 本仓库
2. 创建特性分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

## 📄 许可证

本项目采用 MIT 许可证。

## 🙏 致谢

- 阿里云百练 - 提供强大的LLM能力
- PyPDF2 和 pdfplumber - 提供PDF处理能力
- OpenAI - 提供参考实现

## 📞 联系方式

如有问题或建议，请通过 GitHub Issues 联系我们。

---

**享受智能论文分析的便利！** 🎉