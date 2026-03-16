import logging
import json
from pathlib import Path
from typing import Dict, Any
from datetime import datetime

logger = logging.getLogger(__name__)


class ResultExporter:
    """结果导出器，用于保存分析结果"""
    
    def __init__(self, output_dir: str, output_format: str = "markdown"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.output_format = output_format.lower()
        
        if self.output_format not in ["markdown", "json"]:
            raise ValueError(f"不支持的输出格式: {output_format}")
    
    def export(self, analysis_result: Dict[str, Any], file_name: str) -> Path:
        """导出分析结果到文件"""
        base_name = Path(file_name).stem
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if self.output_format == "markdown":
            output_path = self.output_dir / f"{base_name}_summary_{timestamp}.md"
            content = self._to_markdown(analysis_result, file_name)
        else:
            output_path = self.output_dir / f"{base_name}_summary_{timestamp}.json"
            content = json.dumps(analysis_result, ensure_ascii=False, indent=2)
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        
        logger.info(f"结果已导出到: {output_path}")
        return output_path
    
    def _to_markdown(self, analysis_result: Dict[str, Any], file_name: str) -> str:
        """将分析结果转换为Markdown格式"""
        md_lines = []
        md_lines.append(f"# {Path(file_name).stem} - 论文综述")
        md_lines.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        md_lines.append(f"**原文件名**: {file_name}")
        md_lines.append("")
        
        for key, value in analysis_result.items():
            md_lines.append(f"## {key}")
            md_lines.append("")
            md_lines.append(str(value))
            md_lines.append("")
        
        return "\n".join(md_lines)
    
    def export_batch_summary(self, results: list, output_name: str = "batch_summary") -> Path:
        """导出批处理摘要"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = self.output_dir / f"{output_name}_{timestamp}.json"
        
        batch_data = {
            "generated_at": datetime.now().isoformat(),
            "total_papers": len(results),
            "successful": sum(1 for r in results if r.get("success", False)),
            "failed": sum(1 for r in results if not r.get("success", False)),
            "results": results
        }
        
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(batch_data, f, ensure_ascii=False, indent=2)
        
        logger.info(f"批处理摘要已导出到: {output_path}")
        return output_path
