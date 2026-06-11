import os
from dotenv import load_dotenv  # 这就是帮你读取.env的现成工具


def load_env():
    # 加载.env文件
    load_dotenv()

    # 从环境变量中获取具体的key
    api_key = os.getenv("API_KEY")
    model_name = os.getenv("MODEL_NAME")

    # 打印出来
    print(f"API_KEY: {api_key}")
    print(f"MODEL_NAME: {model_name}")


if __name__ == "__main__":
    load_env()

print(__name__)