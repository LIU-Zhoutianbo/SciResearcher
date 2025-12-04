"""API客户端管理工厂"""
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class ModelFactory:
    """统一的模型客户端工厂"""
    
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.base_url = os.getenv("OPENAI_BASE_URL")
        self._client = None
    
    @property
    def client(self) -> OpenAI:
        """获取OpenAI客户端"""
        if self._client is None:
            self._client = OpenAI(api_key=self.api_key, base_url=self.base_url)
        return self._client
    
    def get_vl_model(self) -> str:
        """获取视觉模型名称"""
        return os.getenv("QWEN_VL_MODEL", "qwen-vl-max")
    
    def get_embed_model(self) -> str:
        """获取嵌入模型名称"""
        return os.getenv("QWEN_EMBED_MODEL", "text-embedding-3-small")
    
    def get_coder_model(self) -> str:
        """获取代码模型名称"""
        return os.getenv("QWEN_CODER_MODEL", "qwen-coder-plus")

# 全局实例
model_factory = ModelFactory()
