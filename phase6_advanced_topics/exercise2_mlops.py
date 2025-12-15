"""
练习2: MLOps基础

目标：
1. 理解MLOps的基本概念和重要性
2. 学会使用MLflow进行实验跟踪
3. 掌握模型版本管理和部署基础

任务：
1. 使用MLflow跟踪机器学习实验
2. 记录模型参数、指标和 artifacts
3. 理解模型注册和部署流程

注意：此练习需要安装mlflow库
"""

# pip install mlflow

try:
    import mlflow
    import mlflow.sklearn
    import pandas as pd
    import numpy as np
    from sklearn.model_selection import train_test_split
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.metrics import mean_squared_error, r2_score
    from sklearn.datasets import load_boston
except ImportError as e:
    print("请先安装必要的库:")
    print("pip install mlflow scikit-learn pandas numpy")
    print(f"导入错误: {e}")
    exit(1)

class MLOpsDemo:
    def __init__(self):
        """初始化MLOps演示"""
        print("初始化MLOps演示环境...")
        
    def load_and_prepare_data(self):
        """加载和准备数据"""
        # 注意：sklearn 1.2.0版本后移除了load_boston函数
        # 我们手动创建类似的数据集用于演示
        np.random.seed(42)
        X = np.random.randn(500, 13)
        # 创建目标变量，使其与某些特征相关
        y = (2*X[:, 0] + 1.5*X[:, 1] - 0.5*X[:, 2] + 
             np.random.randn(500) * 0.1)
        
        # 转换为DataFrame以便更好地处理
        feature_names = [f"feature_{i}" for i in range(13)]
        X_df = pd.DataFrame(X, columns=feature_names)
        
        return train_test_split(X_df, y, test_size=0.2, random_state=42)
    
    def train_model(self, X_train, X_test, y_train, y_test, 
                   n_estimators=100, max_depth=10, random_state=42):
        """训练模型并记录到MLflow"""
        
        # 开始MLflow运行
        with mlflow.start_run():
            # 记录参数
            mlflow.log_param("n_estimators", n_estimators)
            mlflow.log_param("max_depth", max_depth)
            mlflow.log_param("random_state", random_state)
            
            # 训练模型
            model = RandomForestRegressor(
                n_estimators=n_estimators,
                max_depth=max_depth,
                random_state=random_state
            )
            
            model.fit(X_train, y_train)
            
            # 预测
            y_pred_train = model.predict(X_train)
            y_pred_test = model.predict(X_test)
            
            # 计算指标
            train_mse = mean_squared_error(y_train, y_pred_train)
            test_mse = mean_squared_error(y_test, y_pred_test)
            train_r2 = r2_score(y_train, y_pred_train)
            test_r2 = r2_score(y_test, y_pred_test)
            
            # 记录指标
            mlflow.log_metric("train_mse", train_mse)
            mlflow.log_metric("test_mse", test_mse)
            mlflow.log_metric("train_r2", train_r2)
            mlflow.log_metric("test_r2", test_r2)
            
            # 记录模型
            mlflow.sklearn.log_model(model, "model")
            
            # 记录一些特征重要性作为artifacts
            feature_importance = pd.DataFrame({
                'feature': X_train.columns,
                'importance': model.feature_importances_
            }).sort_values('importance', ascending=False)
            
            # 保存特征重要性到CSV
            feature_importance.to_csv("feature_importance.csv", index=False)
            mlflow.log_artifact("feature_importance.csv")
            
            print(f"训练完成!")
            print(f"训练集 MSE: {train_mse:.4f}, R²: {train_r2:.4f}")
            print(f"测试集 MSE: {test_mse:.4f}, R²: {test_r2:.4f}")
            
            return model
    
    def run_experiment(self):
        """运行完整的实验"""
        print("加载数据...")
        X_train, X_test, y_train, y_test = self.load_and_prepare_data()
        
        print("开始实验...")
        # 运行多组实验
        experiments = [
            {"n_estimators": 50, "max_depth": 5},
            {"n_estimators": 100, "max_depth": 10},
            {"n_estimators": 150, "max_depth": 15},
        ]
        
        for i, params in enumerate(experiments):
            print(f"\n运行实验 {i+1}/{len(experiments)}: {params}")
            self.train_model(X_train, X_test, y_train, y_test, **params)

def mlops_concepts_overview():
    """MLOps概念概述"""
    overview = """
MLOps核心概念:

1. 实验跟踪
   - 记录模型参数、超参数
   - 跟踪评估指标
   - 版本控制数据和代码

2. 模型管理
   - 模型注册和版本控制
   - 模型阶段管理 (Staging, Production)
   - 模型审计和血缘关系

3. 持续集成/持续部署 (CI/CD)
   - 自动化模型训练和测试
   - 模型验证和审批流程
   - 自动化部署到生产环境

4. 监控和告警
   - 模型性能监控
   - 数据漂移检测
   - 异常检测和告警

5. 可重现性和治理
   - 实验可重现性
   - 合规性和审计
   - 访问控制和权限管理

常用的MLOps工具:
- MLflow: 实验跟踪和模型管理
- Kubeflow: Kubernetes上的机器学习平台
- Apache Airflow: 工作流编排
- Docker/Kubernetes: 容器化和部署
- Prometheus/Grafana: 监控和可视化
    """
    
    print(overview)

def main():
    """主函数"""
    print("=== MLOps基础演示 ===\n")
    
    # 显示MLOps概念
    mlops_concepts_overview()
    
    # 运行演示
    try:
        demo = MLOpsDemo()
        demo.run_experiment()
        
        print("\n实验完成!")
        print("可以通过以下命令启动MLflow UI查看结果:")
        print("mlflow ui")
        print("然后在浏览器中访问 http://localhost:5000")
        
    except Exception as e:
        print(f"运行实验时出错: {e}")
        print("请确保已安装所有必要的依赖包")

if __name__ == "__main__":
    main()
    
    print("\n=== 练习任务 ===")
    print("1. 添加更多的模型类型进行比较")
    print("2. 实现模型注册和版本管理")
    print("3. 添加数据版本控制")
    print("4. 实现模型性能监控")