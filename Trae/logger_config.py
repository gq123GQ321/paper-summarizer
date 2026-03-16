import logging
import sys
from pathlib import Path
from datetime import datetime


def setup_logger(log_dir: str = "logs", level: int = logging.INFO) -> None:
    """配置日志系统"""
    log_path = Path(log_dir)
    log_path.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = log_path / f"paper_summarizer_{timestamp}.log"
    
    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    logging.info("=" * 60)
    logging.info("论文总结批处理软件启动")
    logging.info(f"日志文件: {log_file}")
    logging.info("=" * 60)
