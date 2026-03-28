
md5_path = "./md5.txt"

# Chroma
collection_name="rag"
persist_directory="./chroma_db"

# spliter
chunk_size= 1000
chunk_overlap= 100
separators =["\n\n","\n",".","!","?","。","！","？"," ",""]

max_spliter_char_number= 1000  # 文本分割阈值

# 相似度K值
similarity_threshold =1     # 检索返回匹配的文档数量

embedding_model_name="text-embedding-v4"
chat_model_name="qwen3-max"
# 添加 API Key（可选，不推荐但可用）
DASHSCOPE_API_KEY = "sk-fee3a8ff32f74bcb999b1aae95e4def3"
#
session_config = {
    "configurable": {
        "session_id": "user_001",
    }
}