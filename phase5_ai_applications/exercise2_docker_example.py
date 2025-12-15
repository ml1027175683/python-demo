"""
练习2: Docker容器化AI应用

目标：
1. 理解Docker的基本概念和使用方法
2. 学会为AI应用创建Docker镜像
3. 掌握容器化部署的流程

任务：
1. 为前面的Flask应用创建Dockerfile
2. 构建和运行Docker镜像
3. 理解容器化部署的优势
"""

# 注意：这是一个说明性的Python文件，实际的Docker操作需要在终端中执行

print("Docker化AI应用指南")
print("=" * 30)

guide_text = """
1. 创建requirements.txt文件
-------------------------
Flask==2.0.1
scikit-learn==0.24.2
numpy==1.21.0
joblib==1.0.1

2. 创建Dockerfile
----------------
FROM python:3.8-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "exercise1_flask_api.py"]

3. 构建Docker镜像
----------------
docker build -t ai-model-api .

4. 运行容器
----------
docker run -p 5000:5000 ai-model-api

5. 访问应用
----------
curl -X POST http://localhost:5000/predict \\
  -H "Content-Type: application/json" \\
  -d '{"features": [5.1, 3.5, 1.4, 0.2]}'

Docker化的优势：
1. 环境一致性：确保在不同环境中运行一致
2. 便于部署：简化部署流程
3. 资源隔离：避免依赖冲突
4. 可扩展性：易于水平扩展
"""

print(guide_text)

# 创建示例文件
print("创建示例文件...")

# requirements.txt内容
requirements_content = """Flask==2.0.1
scikit-learn==0.24.2
numpy==1.21.0
joblib==1.0.1
"""

# Dockerfile内容
dockerfile_content = """FROM python:3.8-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "exercise1_flask_api.py"]
"""

# 保存示例文件内容到注释中
print("requirements.txt内容:")
print(requirements_content)
print("\nDockerfile内容:")
print(dockerfile_content)

print("\n=== 练习任务 ===")
print("1. 在实际环境中创建上述文件并构建Docker镜像")
print("2. 尝试使用Docker Compose管理多个服务")
print("3. 将容器部署到云平台（如Azure Container Instances或AWS ECS）")