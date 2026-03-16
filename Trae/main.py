#!/usr/bin/env python3
"""论文总结批处理软件主程序"""

import argparse
import logging
import sys
from pathlib import Path
from typing import List, Dict, Any
from tqdm import tqdm

from scanner import PaperScanner
from parser import PaperParser
from analyzer import PaperAnalyzer
from exporter import ResultExporter
from logger_config import setup_logger

logger = logging.getLogger(__name__)


class PaperSummarizer:
    """论文总结批处理主类"""
    
    def __init__(self, input_dir: str, output_dir: str, output_format: str = "markdown", 
                 recursive: bool = True):
        self.input_dir = input_dir
        self.output_dir = output_dir
        self.output_format = output_format
        self.recursive = recursive
        
        self.scanner = PaperScanner(input_dir)
        self.analyzer = PaperAnalyzer()
        self.exporter = ResultExporter(output_dir, output_format)
    
    def process_single_paper(self, file_path: Path) -> Dict[str, Any]:
        """处理单篇论文"""
        result = {
            "file_name": file_path.name,
            "file_path": str(file_path),
            "success": False,
            "error": None,
            "output_path": None
        }
        
        try:
            logger.info(f"开始处理: {file_path.name}")
            
            parser = PaperParser(file_path)
            paper_content = parser.parse()
            
            analysis_result = self.analyzer.analyze(paper_content, file_path.name)
            
            output_path = self.exporter.export(analysis_result, file_path.name)
            
            result["success"] = True
            result["output_path"] = str(output_path)
            
            logger.info(f"成功处理: {file_path.name}")
            
        except Exception as e:
            error_msg = str(e)
            result["error"] = error_msg
            logger.error(f"处理 {file_path.name} 失败: {error_msg}")
        
        return result
    
    def process_all(self) -> List[Dict[str, Any]]:
        """处理所有论文"""
        papers = self.scanner.scan(recursive=self.recursive)
        
        if not papers:
            logger.warning("未找到任何论文文件")
            return []
        
        logger.info(f"开始处理 {len(papers)} 篇论文")
        
        results = []
        for paper_path in tqdm(papers, desc="处理论文", unit="篇"):
            result = self.process_single_paper(paper_path)
            results.append(result)
        
        successful = sum(1 for r in results if r["success"])
        failed = len(results) - successful
        
        logger.info(f"处理完成: 成功 {successful} 篇, 失败 {failed} 篇")
        
        if results:
            self.exporter.export_batch_summary(results)
        
        return results


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="论文总结批处理软件 - 自动扫描并分析学术论文",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python main.py -i ./papers -o ./output
  python main.py -i ./papers -o ./output -f json
  python main.py -i ./papers -o ./output --no-recursive
        """
    )
    
    parser.add_argument(
        "-i", "--input",
        required=True,
        help="输入目录路径，包含待处理的论文文件"
    )
    
    parser.add_argument(
        "-o", "--output",
        required=True,
        help="输出目录路径，用于保存分析结果"
    )
    
    parser.add_argument(
        "-f", "--format",
        choices=["markdown", "json"],
        default="markdown",
        help="输出格式 (默认: markdown)"
    )
    
    parser.add_argument(
        "--no-recursive",
        action="store_true",
        help="不递归扫描子目录"
    )
    
    parser.add_argument(
        "-l", "--log-dir",
        default="logs",
        help="日志目录路径 (默认: logs)"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="显示详细日志"
    )
    
    args = parser.parse_args()
    
    log_level = logging.DEBUG if args.verbose else logging.INFO
    setup_logger(args.log_dir, log_level)
    
    try:
        summarizer = PaperSummarizer(
            input_dir=args.input,
            output_dir=args.output,
            output_format=args.format,
            recursive=not args.no_recursive
        )
        
        results = summarizer.process_all()
        
        successful = sum(1 for r in results if r["success"])
        failed = len(results) - successful
        
        print(f"\n{'='*60}")
        print(f"处理统计:")
        print(f"  总计: {len(results)} 篇")
        print(f"  成功: {successful} 篇")
        print(f"  失败: {failed} 篇")
        print(f"{'='*60}")
        
        if failed > 0:
            print(f"\n失败的文件:")
            for r in results:
                if not r["success"]:
                    print(f"  - {r['file_name']}: {r['error']}")
        
        sys.exit(0 if failed == 0 else 1)
        
    except KeyboardInterrupt:
        logger.warning("用户中断程序")
        sys.exit(130)
    except Exception as e:
        logger.error(f"程序运行出错: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
