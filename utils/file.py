"""按相对项目根目录的路径处理文件，业务层只传路径和内容。"""

import json
from pathlib import Path


def get_project_path(relative_path):
    """根据相对项目根目录的路径，返回对应的绝对路径。"""
    # utils/file.py 的上两级是项目根目录
    return Path(__file__).resolve().parents[1] / relative_path


def write_json(relative_path, content):
    """把内容按 JSON 写到相对项目根目录的文件。"""
    file_path = get_project_path(relative_path)
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(
            content,
            file,
            ensure_ascii=False,
            indent=4,
        )
        file.write("\n")
