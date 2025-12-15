"""
练习3: 自然语言处理(NLP)

目标：
1. 理解自然语言处理的基本概念
2. 学会使用深度学习处理文本数据
3. 掌握文本分类任务的实现方法

任务：
1. 使用IMDB电影评论数据集进行情感分析
2. 实现基于RNN和CNN的文本分类模型
3. 比较不同模型的性能

注意：此练习需要安装tensorflow-datasets库
"""

import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing.sequence import pad_sequences

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 设置随机种子以确保结果可重现
np.random.seed(42)
tf.random.set_seed(42)

# 1. 加载IMDB数据集
print("正在加载IMDB数据集...")
vocab_size = 10000
max_length = 500

(X_train, y_train), (X_test, y_test) = imdb.load_data(num_words=vocab_size)

print(f"训练集样本数: {len(X_train)}")
print(f"测试集样本数: {len(X_test)}")
print(f"第一个样本长度: {len(X_train[0])}")
print(f"第二个样本长度: {len(X_train[1])}")

# 2. 数据预处理
# 查看词汇索引
word_index = imdb.get_word_index()
reverse_word_index = dict([(value, key) for (key, value) in word_index.items()])

# 解码第一条影评
def decode_review(text):
    return ' '.join([reverse_word_index.get(i - 3, '?') for i in text])

print("\n第一条影评示例:")
print(decode_review(X_train[0]))
print(f"标签: {'正面' if y_train[0] == 1 else '负面'}")

# 序列填充/截断，使所有序列具有相同长度
X_train = pad_sequences(X_train, maxlen=max_length)
X_test = pad_sequences(X_test, maxlen=max_length)

print(f"\n处理后训练集形状: {X_train.shape}")
print(f"处理后测试集形状: {X_test.shape}")

# 3. 构建简单RNN模型
def create_rnn_model():
    model = keras.Sequential([
        layers.Embedding(vocab_size, 16, input_length=max_length),
        layers.SimpleRNN(32, dropout=0.2, recurrent_dropout=0.2),
        layers.Dense(1, activation='sigmoid')
    ])
    return model

# 4. 构建LSTM模型
def create_lstm_model():
    model = keras.Sequential([
        layers.Embedding(vocab_size, 16, input_length=max_length),
        layers.LSTM(32, dropout=0.2, recurrent_dropout=0.2),
        layers.Dense(1, activation='sigmoid')
    ])
    return model

# 5. 构建CNN模型
def create_cnn_model():
    model = keras.Sequential([
        layers.Embedding(vocab_size, 16, input_length=max_length),
        layers.Conv1D(32, 3, activation='relu'),
        layers.GlobalMaxPooling1D(),
        layers.Dense(16, activation='relu'),
        layers.Dropout(0.5),
        layers.Dense(1, activation='sigmoid')
    ])
    return model

# 6. 训练和比较不同模型
models = {
    'RNN': create_rnn_model(),
    'LSTM': create_lstm_model(),
    'CNN': create_cnn_model()
}

histories = {}

for name, model in models.items():
    print(f"\n正在训练{name}模型...")
    
    model.compile(optimizer='adam',
                  loss='binary_crossentropy',
                  metrics=['accuracy'])
    
    history = model.fit(X_train, y_train,
                        batch_size=32,
                        epochs=5,
                        validation_data=(X_test, y_test),
                        verbose=1)
    
    histories[name] = history
    
    test_loss, test_accuracy = model.evaluate(X_test, y_test, verbose=0)
    print(f"{name}模型测试准确率: {test_accuracy:.4f}")

# 7. 可视化模型性能比较
plt.figure(figsize=(15, 5))

# 训练准确率比较
plt.subplot(1, 3, 1)
for name, history in histories.items():
    plt.plot(history.history['accuracy'], label=f'{name}训练')
plt.title('训练准确率比较')
plt.xlabel('轮次')
plt.ylabel('准确率')
plt.legend()

# 验证准确率比较
plt.subplot(1, 3, 2)
for name, history in histories.items():
    plt.plot(history.history['val_accuracy'], label=f'{name}验证')
plt.title('验证准确率比较')
plt.xlabel('轮次')
plt.ylabel('准确率')
plt.legend()

# 验证损失比较
plt.subplot(1, 3, 3)
for name, history in histories.items():
    plt.plot(history.history['val_loss'], label=f'{name}验证')
plt.title('验证损失比较')
plt.xlabel('轮次')
plt.ylabel('损失')
plt.legend()

plt.tight_layout()
plt.show()

# 8. 预测示例
# 使用最佳模型进行预测
best_model_name = max(histories.keys(), key=lambda k: max(histories[k].history['val_accuracy']))
best_model = models[best_model_name]

# 预测前10个测试样本
predictions = best_model.predict(X_test[:10])
predicted_labels = (predictions > 0.5).astype(int).flatten()

print(f"\n使用{best_model_name}模型进行预测:")
for i in range(10):
    review_text = decode_review(X_test[i])
    sentiment = "正面" if predicted_labels[i] == 1 else "负面"
    true_sentiment = "正面" if y_test[i] == 1 else "负面"
    status = "✓" if predicted_labels[i] == y_test[i] else "✗"
    print(f"评论{i+1}: {sentiment} ({true_sentiment}) {status}")

# 9. 练习任务
print("\n=== 练习任务 ===")
# TODO: 实现双向LSTM模型并比较效果
# TODO: 使用预训练的词向量(如Word2Vec, GloVe)改进模型
# TODO: 尝试文本生成任务，如生成电影评论

# 在这里完成你的练习代码