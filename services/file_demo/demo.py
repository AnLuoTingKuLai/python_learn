# 使用方式
# 在main.py
# from services.file_demo.demo import init as file_demo_init
# file_demo_init()

# JSON 用户列表：添加写入前 3 条，append 追加第 4 条
USER_LIST = [
    {"id": 1, "name": "Tom", "enabled": True, "salary": 15000},
    {"id": 2, "name": "Jack", "enabled": False, "salary": 12000},
    {"id": 3, "name": "Lucy", "enabled": True, "salary": 18000},
    {"id": 4, "name": "Mike", "enabled": True, "salary": 20000},
]


# 文件读写
def init():
    """演示用 JSON 格式写入和追加用户数据，再读取输出。"""
    import json
    import logging

    from services.file_demo.file.file_wr import FileManager

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    file_path = FileManager.get_file_path("users.json")
    my_file = FileManager(file_path)

    # JSON 数组不能直接用 a 拼到文件末尾，否则会变成两段 JSON，无法一次 loads
    # 添加：w 模式覆盖写入前 3 个用户
    add_user_list = USER_LIST[:3]
    my_file.file_write(
        content=json.dumps(add_user_list, ensure_ascii=False, indent=4) + "\n",
        mode="w",
    )

    # 追加：先读出原 JSON 数组，加入 Mike 后再整份写回
    append_user = USER_LIST[3]
    file_content = my_file.file_read(mode="read")
    user_list = json.loads(file_content)
    user_list.append(append_user)
    my_file.file_write(
        content=json.dumps(user_list, ensure_ascii=False, indent=4) + "\n",
        mode="w",
    )

    my_file.file_read()
    my_file.file_print()
