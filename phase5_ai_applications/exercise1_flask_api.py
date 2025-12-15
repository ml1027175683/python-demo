"""
练习1: 使用Flask构建AI模型API服务

目标：
1. 学会使用Flask构建Web API
2. 掌握将机器学习模型集成到Web服务中
3. 理解RESTful API设计原则

任务：
1. 创建一个简单的Flask应用提供机器学习模型服务
2. 实现模型预测接口
3. 添加健康检查和模型信息接口
"""

from flask import Flask, request, jsonify
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.datasets import load_iris

# 初始化Flask应用
app = Flask(__name__)

# 模拟加载训练好的模型
# 在实际应用中，你会从文件加载模型
def load_model():
    # 为了演示，我们在这里训练一个简单的模型
    iris = load_iris()
    X, y = iris.data, iris.target
    
    model = LogisticRegression(max_iter=200)
    model.fit(X, y)
    
    # 在实际应用中，你可能会这样做：
    # with open('model.pkl', 'rb') as f:
    #     model = pickle.load(f)
    
    return model, iris.feature_names, iris.target_names

# 加载模型和相关信息
model, feature_names, target_names = load_model()

@app.route('/')
def home():
    """主页路由"""
    return '''
    <h1>AI模型API服务</h1>
    <p>欢迎使用机器学习模型API服务!</p>
    <ul>
        <li><a href="/predict">/predict</a> - 进行预测</li>
        <li><a href="/model/info">/model/info</a> - 获取模型信息</li>
        <li><a href="/health">/health</a> - 健康检查</li>
    </ul>
    '''

@app.route('/health')
def health_check():
    """健康检查接口"""
    return jsonify({
        'status': 'healthy',
        'message': 'API服务运行正常'
    })

@app.route('/model/info')
def model_info():
    """模型信息接口"""
    return jsonify({
        'model_type': 'Logistic Regression',
        'features': feature_names,
        'classes': target_names.tolist(),
        'feature_count': len(feature_names),
        'class_count': len(target_names)
    })

@app.route('/predict', methods=['POST'])
def predict():
    """预测接口"""
    try:
        # 获取请求数据
        data = request.get_json()
        
        # 检查必需字段
        if not data or 'features' not in data:
            return jsonify({
                'error': '缺少features字段',
                'message': '请提供特征数据'
            }), 400
        
        features = data['features']
        
        # 验证特征数量
        if len(features) != len(feature_names):
            return jsonify({
                'error': '特征数量不匹配',
                'message': f'需要{len(feature_names)}个特征，但提供了{len(features)}个'
            }), 400
        
        # 转换为numpy数组并reshape
        features_array = np.array(features).reshape(1, -1)
        
        # 进行预测
        prediction = model.predict(features_array)[0]
        probability = model.predict_proba(features_array)[0]
        
        # 返回结果
        return jsonify({
            'prediction': {
                'class_index': int(prediction),
                'class_name': target_names[prediction],
                'probability': float(max(probability)),
                'all_probabilities': {
                    target_names[i]: float(prob) 
                    for i, prob in enumerate(probability)
                }
            }
        })
        
    except Exception as e:
        return jsonify({
            'error': '预测失败',
            'message': str(e)
        }), 500

@app.route('/batch_predict', methods=['POST'])
def batch_predict():
    """批量预测接口"""
    try:
        # 获取请求数据
        data = request.get_json()
        
        # 检查必需字段
        if not data or 'samples' not in data:
            return jsonify({
                'error': '缺少samples字段',
                'message': '请提供样本数据'
            }), 400
        
        samples = data['samples']
        
        # 验证每个样本
        for i, sample in enumerate(samples):
            if len(sample) != len(feature_names):
                return jsonify({
                    'error': '特征数量不匹配',
                    'message': f'样本{i+1}: 需要{len(feature_names)}个特征，但提供了{len(sample)}个'
                }), 400
        
        # 转换为numpy数组
        samples_array = np.array(samples)
        
        # 进行批量预测
        predictions = model.predict(samples_array)
        probabilities = model.predict_proba(samples_array)
        
        # 返回结果
        results = []
        for i in range(len(samples)):
            results.append({
                'sample_index': i,
                'prediction': {
                    'class_index': int(predictions[i]),
                    'class_name': target_names[predictions[i]],
                    'probability': float(max(probabilities[i])),
                    'all_probabilities': {
                        target_names[j]: float(prob) 
                        for j, prob in enumerate(probabilities[i])
                    }
                }
            })
        
        return jsonify({
            'results': results
        })
        
    except Exception as e:
        return jsonify({
            'error': '批量预测失败',
            'message': str(e)
        }), 500

if __name__ == '__main__':
    print("正在启动AI模型API服务...")
    print("访问 http://localhost:5000 查看API文档")
    app.run(debug=True, host='0.0.0.0', port=5000)