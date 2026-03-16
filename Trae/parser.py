import logging
from pathlib import Path
from typing import Dict, Any, Optional
import pdfplumber

logger = logging.getLogger(__name__)


class PaperParser:
    """论文解析器，用于提取PDF论文的内容"""
    
    def __init__(self, file_path: Path):
        self.file_path = file_path
        if not self.file_path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")
    
    def parse(self) -> Dict[str, Any]:
        """解析PDF论文，返回提取的内容"""
        logger.info(f"正在解析论文: {self.file_path.name}")
        
        try:
            content = {
                "text": "",
                "figure_captions": [],
                "table_captions": [],
                "metadata": {}
            }
            
            with pdfplumber.open(self.file_path) as pdf:
                content["metadata"] = self._extract_metadata(pdf)
                
                for page_num, page in enumerate(pdf.pages, 1):
                    logger.debug(f"处理第 {page_num} 页")
                    
                    page_text = page.extract_text()
                    if page_text:
                        content["text"] += f"\n\n--- 第 {page_num} 页 ---\n\n"
                        content["text"] += page_text
                    
                    tables = page.extract_tables()
                    if tables:
                        content["table_captions"].extend(self._extract_table_info(tables, page_num))
                    
                    images = page.images
                    if images:
                        content["figure_captions"].extend(self._extract_figure_info(images, page_num))
            
            logger.info(f"成功解析论文: {self.file_path.name}, 总字符数: {len(content['text'])}")
            return content
            
        except Exception as e:
            logger.error(f"解析论文 {self.file_path.name} 时出错: {e}")
            raise
    
    def _extract_metadata(self, pdf) -> Dict[str, Any]:
        """从PDF中提取元数据"""
        metadata = pdf.metadata
        return {
            "title": metadata.get("Title", ""),
            "author": metadata.get("Author", ""),
            "subject": metadata.get("Subject", ""),
            "creator": metadata.get("Creator", ""),
            "producer": metadata.get("Producer", ""),
            "creation_date": str(metadata.get("CreationDate", "")),
            "modification_date": str(metadata.get("ModDate", "")),
            "page_count": len(pdf.pages)
        }
    
    def _extract_table_info(self, tables, page_num: int) -> list:
        """提取表格信息"""
        table_info = []
        for i, table in enumerate(tables, 1):
            table_info.append({
                "page": page_num,
                "table_number": i,
                "rows": len(table),
                "columns": len(table[0]) if table else 0
            })
        return table_info
    
    def _extract_figure_info(self, images, page_num: int) -> list:
        """提取图片信息"""
        figure_info = []
        for i, image in enumerate(images, 1):
            figure_info.append({
                "page": page_num,
                "figure_number": i,
                "x0": image.get("x0", 0),
                "y0": image.get("y0", 0),
                "x1": image.get("x1", 0),
                "y1": image.get("y1", 0)
            })
        return figure_info
