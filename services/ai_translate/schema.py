"""翻译图状态结构：原文 + 目标语 → 初译 / 润色两份结果。"""

from typing import TypedDict


class AiTranslateGraphState(TypedDict):
    """翻译图状态：原文 + 目标语 → 初译 / 润色两份结果。"""

    language: str
    text: str
    translation: str
    polished: str
