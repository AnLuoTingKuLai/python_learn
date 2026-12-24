# 使用方式
# 在main.py
# from services.file_demo.demo import init as file_demo_init
# file_demo_init()

# 文件读写
def init():
    """演示用户文件的写入、读取和逐行输出。"""
    import logging
    from services.file_demo.file import FileManager

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    # 1. 使用 w 模式创建 users.txt。
    # 2. 写入三行用户名称：Tom、Jack、Lucy。
    # 3. 使用 r 模式读取文件。
    # 4. 使用 readlines() 获取所有行。
    # 5. 使用循环打印每个用户名称，去掉换行符。
    # 6. 所有文件操作都必须使用 with。
    file_path = FileManager.get_file_path("users.text")

    my_file = FileManager(file_path)
    content_list = ["Tom", "Jack", "Lucy"]

    for user in content_list:
        print("用户列表", user)
        my_file.file_write(
            content=f"{user} \n",
            mode="a",
        )

    # 添加 Mike 用户
    my_file.file_write(
        content="Mike \n",
        mode="a",
    )

    my_file.file_read()
    my_file.file_print()
