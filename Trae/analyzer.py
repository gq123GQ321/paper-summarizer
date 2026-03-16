import logging
import json
import time
from typing import Dict, Any
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
import os

logger = logging.getLogger(__name__)

load_dotenv()


class PaperAnalyzer:
    """论文分析器，使用LLM分析论文内容"""
    
    SYSTEM_PROMPT = """你是一个专业的学术论文分析助手，擅长深度解析计算机科学和人工智能领域的学术论文。你的任务是阅读论文并生成结构化的详细综述，帮助研究人员快速理解论文的核心内容。请确保分析全面，准确，客观，并突出论文的创新点和潜在价值。"""
    
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
        
        if not api_key:
            raise ValueError("OPENAI_API_KEY 环境变量未设置，请在 .env 文件中配置")
        
        for key in list(os.environ.keys()):
            if key.startswith('OPENAI_') and ('PROXY' in key or 'proxy' in key):
                del os.environ[key]
        
        self.client = OpenAI(
            api_key=api_key,
            base_url=base_url,
            http_client=None
        )
        self.model = os.getenv("OPENAI_MODEL", "gpt-4-turbo-preview")
        self.max_retries = int(os.getenv("MAX_RETRIES", "3"))
        self.timeout = int(os.getenv("TIMEOUT", "300"))
    
    def analyze(self, paper_content: Dict[str, Any], file_name: str) -> Dict[str, Any]:
        """分析论文内容，生成结构化综述"""
        logger.info(f"开始分析论文: {file_name}")
        
        user_prompt = self._build_user_prompt(paper_content, file_name)
        
        for attempt in range(self.max_retries):
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": self.SYSTEM_PROMPT},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=0.7,
                    timeout=self.timeout
                )
                
                result_text = response.choices[0].message.content.strip()
                analysis_result = self._parse_response(result_text)
                
                logger.info(f"成功分析论文: {file_name}")
                return analysis_result
                
            except Exception as e:
                logger.warning(f"分析论文 {file_name} 时出错 (尝试 {attempt + 1}/{self.max_retries}): {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(2 ** attempt)
                else:
                    logger.error(f"分析论文 {file_name} 失败，已达到最大重试次数")
                    raise
    
    def _build_user_prompt(self, paper_content: Dict[str, Any], file_name: str) -> str:
        """构建用户提示词"""
        text = paper_content.get("text", "")
        metadata = paper_content.get("metadata", {})
        figure_captions = paper_content.get("figure_captions", [])
        table_captions = paper_content.get("table_captions", [])
        
        prompt = f"""请分析以下学术论文，并生成包含以下20个必填部分的结构化综述报告：

1.基本信息（必须包含：论文标题，作者，作者单位，发表年份，期刊/会议名称，DOI）
2.研究动机
3.核心假设
4.研究设计
5.数据来源
6.方法与技术
7.分析流程
8.数据分析方法
9.核心发现
10.实验结果
11.辅助结果
12.结论
13.贡献
14.关联性
15.亮点
16.图表信息
17.评价
18.疑问
19.启发
20.参考文献

请以JSON格式输出，每个部分作为一个键。如果某些信息无法从论文中获取，请注明"未明确说明"。

论文文件名：{file_name}

论文元数据：
{json.dumps(metadata, ensure_ascii=False, indent=2)}

图表信息：
图数量: {len(figure_captions)}
表数量: {len(table_captions)}

论文正文内容：
{text[:120000]}
"""
        return prompt
    
    def _parse_response(self, response_text: str) -> Dict[str, Any]:
        """解析LLM响应"""
        try:
            json_match = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            if json_match != -1 and json_end > json_match:
                json_str = response_text[json_match:json_end]
                result = json.loads(json_str)
                return self._ensure_structure(result)
        except json.JSONDecodeError:
            logger.warning("无法直接解析JSON，尝试手动构建结构")
        
        return self._manual_parse(response_text)
    
    def _ensure_structure(self, result: Dict[str, Any]) -> Dict[str, Any]:
        """确保返回结果包含所有必填部分"""
        required_fields = [
            "1.基本信息", "2.研究动机", "3.核心假设", "4.研究设计", "5.数据来源",
            "6.方法与技术", "7.分析流程", "8.数据分析方法", "9.核心发现", "10.实验结果",
            "11.辅助结果", "12.结论", "13.贡献", "14.关联性", "15.亮点",
            "16.图表信息", "17.评价", "18.疑问", "19.启发", "20.参考文献"
        ]
        
        for field in required_fields:
            if field not in result:
                result[field] = "未明确说明"
        
        return result
    
    def _manual_parse(self, text: str) -> Dict[str, Any]:
        """手动解析响应文本"""
        result = {}
        required_fields = [
            "1.基本信息", "2.研究动机", "3.核心假设", "4.研究设计", "5.数据来源",
            "6.方法与技术", "7.分析流程", "8.数据分析方法", "9.核心发现", "10.实验结果",
            "11.辅助结果", "12.结论", "13.贡献", "14.关联性", "15.亮点",
            "16.图表信息", "17.评价", "18.疑问", "19.启发", "20.参考文献"
        ]
        
        for field in required_fields:
            result[field] = "未明确说明"
        
        return result
