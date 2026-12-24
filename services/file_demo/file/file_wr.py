import json
import logging
from pathlib import Path

ALLOW_READ_MODE_LIST = ("read", "readline", "readlines")
ALLOW_WRITE_MODE_LIST = ("w", "a")


class FileManager:
    """文件读写封装：支持按文件名定位路径，并按模式读取、写入和逐行输出。"""

    def __init__(self, file_path):
        self.__file_path = file_path

    @staticmethod
    def get_file_path(file_name):
        """根据文件名返回项目 data 目录下的完整路径。"""
        if not file_name:
            raise ValueError("请输入文件名")

        current_path = Path(__file__).resolve().parent
        for parent_path in [current_path, *current_path.parents]:
            # 根目录同时包含入口文件和业务目录
            if (parent_path / "main.py").exists() and (parent_path / "services").is_dir():
                data_dir = parent_path / "data"
                data_dir.mkdir(exist_ok=True)
                return data_dir / file_name
        raise FileNotFoundError("未找到项目根目录")

    def _get_file_path(self, file_path=None):
        """未传路径时使用初始化保存的默认路径。"""
        if file_path is None:
            file_path = self.__file_path
        if not file_path:
            raise ValueError("请输入正确的路径")
        return file_path

    def _format_json_text(self, file_text):
        """能解析成 JSON 时返回缩进后的文本，否则原样返回。"""
        try:
            json_data = json.loads(file_text)
        except json.JSONDecodeError:
            return file_text
        return json.dumps(json_data, ensure_ascii=False, indent=4)

    def file_read(self, file_path=None, mode="read"):
        """按 read、readline 或 readlines 读取文件内容；JSON 会格式化后再返回。"""
        file_content = None
        file_path = self._get_file_path(file_path)

        if mode not in ALLOW_READ_MODE_LIST:
            raise ValueError("mode 只能是 read、readline、readlines")

        try:
            with open(file_path, encoding="utf-8") as file:
                file_content = getattr(file, mode)()
        except FileNotFoundError as error:
            logging.error("文件不存在：%s", error)
        except PermissionError as error:
            logging.error("没有文件访问权限：%s", error)
        else:
            # read 读到的是整份文本，可直接按 JSON 格式化
            if mode == "read":
                file_content = self._format_json_text(file_content)
            # readlines 先拼回全文再格式化，保证 JSON 仍按多行缩进展示
            elif mode == "readlines":
                formatted_text = self._format_json_text("".join(file_content))
                file_content = formatted_text.splitlines(keepends=True)

            logging.info("文件读取模式: %s", mode)
            # readlines 返回的是行列表，日志里拼回文本，避免 JSON 被打印成一行数组
            if mode == "readlines":
                logging.info("文件读取成功: %s", "".join(file_content))
            else:
                logging.info("文件读取成功: %s", file_content)
            return file_content

    def file_write(self, content, file_path=None, mode="w"):
        """按 w 或 a 模式写入文件内容。"""
        file_path = self._get_file_path(file_path)
        if not content:
            raise ValueError("请输入写入的内容")
        if mode not in ALLOW_WRITE_MODE_LIST:
            raise ValueError("mode 只能是 w、a")

        try:
            with open(file_path, mode, encoding="utf-8") as file:
                file.write(content)
        except FileNotFoundError as error:
            logging.error("文件不存在：%s", error)
        except PermissionError as error:
            logging.error("没有文件访问权限：%s", error)
        else:
            logging.info("文件写入成功")

    def file_print(self, file_path=None, isStrip=False):
        """按行读取文件并输出；isStrip 为 True 时去掉换行符。"""
        file_content = self.file_read(
            file_path=file_path,
            mode="readlines",
        )
        for line in file_content:
            # 默认只去掉行尾换行，保留 JSON 缩进；isStrip 为 True 时再去掉两侧空白
            print_line = line.rstrip("\n")
            if isStrip:
                print_line = print_line.strip()
            logging.info(print_line)

        logging.info("循环输出")
