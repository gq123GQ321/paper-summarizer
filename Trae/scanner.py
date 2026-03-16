import os
import logging
from pathlib import Path
from typing import List, Set

logger = logging.getLogger(__name__)


class PaperScanner:
    """目录扫描器，用于识别和收集论文文件"""
    
    SUPPORTED_EXTENSIONS: Set[str] = {'.pdf'}
    
    def __init__(self, input_dir: str):
        self.input_dir = Path(input_dir)
        if not self.input_dir.exists():
            raise FileNotFoundError(f"输入目录不存在: {input_dir}")
        if not self.input_dir.is_dir():
            raise NotADirectoryError(f"路径不是目录: {input_dir}")
    
    def scan(self, recursive: bool = True) -> List[Path]:
        """扫描目录，返回所有支持的论文文件路径"""
        papers: List[Path] = []
        
        try:
            if recursive:
                logger.info(f"递归扫描目录: {self.input_dir}")
                for root, dirs, files in os.walk(self.input_dir):
                    for file in files:
                        file_path = Path(root) / file
                        if self._is_supported_file(file_path):
                            papers.append(file_path)
            else:
                logger.info(f"扫描目录: {self.input_dir}")
                for item in self.input_dir.iterdir():
                    if item.is_file() and self._is_supported_file(item):
                        papers.append(item)
            
            logger.info(f"找到 {len(papers)} 篇论文文件")
            return sorted(papers)
        
        except Exception as e:
            logger.error(f"扫描目录时出错: {e}")
            raise
    
    def _is_supported_file(self, file_path: Path) -> bool:
        """检查文件是否为支持的论文格式"""
        return file_path.suffix.lower() in self.SUPPORTED_EXTENSIONS
    
    @classmethod
    def get_supported_formats(cls) -> List[str]:
        """获取支持的文件格式列表"""
        return list(cls.SUPPORTED_EXTENSIONS)
