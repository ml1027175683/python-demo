"""
练习3: 简单聊天机器人

目标：
1. 理解聊天机器人的基本原理
2. 学会构建基于规则的聊天机器人
3. 掌握与用户交互的基本方法

任务：
1. 实现一个基于规则的简单聊天机器人
2. 添加意图识别和响应生成功能
3. 扩展机器人的知识库和对话能力
"""

import re
import random
import json

class SimpleChatBot:
    def __init__(self):
        # 定义意图和对应的模式
        self.intents = {
            'greeting': {
                'patterns': [r'你好', r'您好', r'hello', r'hi', r'hey'],
                'responses': [
                    '你好！有什么我可以帮助你的吗？',
                    '您好！很高兴见到你！',
                    '嗨！今天过得怎么样？'
                ]
            },
            'goodbye': {
                'patterns': [r'再见', r'拜拜', r'bye', r'goodbye'],
                'responses': [
                    '再见！祝你有美好的一天！',
                    '拜拜！期待下次再聊！',
                    '再见！保持联系哦！'
                ]
            },
            'thanks': {
                'patterns': [r'谢谢', r'thank', r'感谢'],
                'responses': [
                    '不客气！',
                    '很高兴能帮到你！',
                    '这是我的荣幸！'
                ]
            },
            'name': {
                'patterns': [r'你叫什么', r'你的名字', r'what.*name'],
                'responses': [
                    '我是AI助手，你可以叫我小AI！',
                    '我的名字是AI助手，很高兴为你服务！',
                    '你可以叫我小助手，我是你的AI伙伴！'
                ]
            },
            'help': {
                'patterns': [r'帮助', r'help', r'你能做什么'],
                'responses': [
                    '我可以和你聊天，回答简单问题，或者帮你打发时间！',
                    '我能做的事包括聊天、回答问题等，有什么需要帮忙的吗？',
                    '我是聊天机器人，可以陪你聊天解闷！'
                ]
            },
            'weather': {
                'patterns': [r'天气', r'温度', r'weather'],
                'responses': [
                    '我无法获取实时天气信息，建议你查看天气预报应用！',
                    '抱歉，我不能获取实时天气数据，试试手机天气应用吧！'
                ]
            },
            'joke': {
                'patterns': [r'笑话', r'joke', r'搞笑'],
                'responses': [
                    '为什么程序员喜欢黑暗？因为光明中有太多bug！',
                    '为什么电脑去医院？因为它需要"重启"一下！',
                    '为什么Python开发者不喜欢晒太阳？因为会遇到太多的Java！'
                ]
            }
        }
        
        # 未知意图的回复
        self.default_responses = [
            '我不太明白你的意思，能换个说法吗？',
            '抱歉，我没有理解你说的话。',
            '能详细解释一下吗？',
            '有趣的话题！不过我不太懂，能教教我吗？'
        ]
    
    def preprocess_text(self, text):
        """文本预处理"""
        # 转换为小写并去除多余空格
        text = text.lower().strip()
        return text
    
    def classify_intent(self, text):
        """意图分类"""
        text = self.preprocess_text(text)
        
        # 遍历所有意图模式
        for intent, data in self.intents.items():
            for pattern in data['patterns']:
                if re.search(pattern, text):
                    return intent
        
        return None
    
    def generate_response(self, intent):
        """生成回复"""
        if intent and intent in self.intents:
            responses = self.intents[intent]['responses']
            return random.choice(responses)
        else:
            return random.choice(self.default_responses)
    
    def chat(self, user_input):
        """处理用户输入并返回回复"""
        intent = self.classify_intent(user_input)
        response = self.generate_response(intent)
        return response
    
    def run(self):
        """运行聊天机器人"""
        print("AI聊天机器人已启动！")
        print("输入'退出'或'quit'结束对话")
        print("-" * 30)
        
        while True:
            try:
                user_input = input("你: ").strip()
                
                # 检查退出条件
                if user_input.lower() in ['退出', 'quit', 'exit', 'bye']:
                    print("AI: 再见！很高兴和你聊天！")
                    break
                
                # 处理空输入
                if not user_input:
                    print("AI: 你好像没有说话呢，能说点什么吗？")
                    continue
                
                # 生成并输出回复
                response = self.chat(user_input)
                print(f"AI: {response}")
                
            except KeyboardInterrupt:
                print("\nAI: 再见！很高兴和你聊天！")
                break
            except Exception as e:
                print(f"AI: 发生了一点小错误: {e}")

# 基于机器学习的简单意图分类器
class MLChatBot(SimpleChatBot):
    def __init__(self):
        super().__init__()
        # 在实际应用中，这里会加载训练好的模型
        print("初始化基于机器学习的聊天机器人...")
    
    # 这里可以添加更复杂的意图识别逻辑
    # 比如使用TF-IDF + SVM 或者神经网络模型

def main():
    """主函数"""
    print("选择聊天机器人类型:")
    print("1. 基于规则的简单聊天机器人")
    print("2. 基于机器学习的聊天机器人")
    
    choice = input("请输入选择 (1 或 2): ").strip()
    
    if choice == "1":
        bot = SimpleChatBot()
    elif choice == "2":
        bot = MLChatBot()
    else:
        print("无效选择，使用默认的简单聊天机器人")
        bot = SimpleChatBot()
    
    # 运行聊天机器人
    bot.run()

# 示例用法
if __name__ == "__main__":
    # 直接运行示例对话
    print("=== 聊天机器人示例对话 ===")
    bot = SimpleChatBot()
    
    test_inputs = [
        "你好",
        "你叫什么名字？",
        "能讲个笑话吗？",
        "今天天气怎么样？",
        "谢谢你的帮助",
        "再见"
    ]
    
    for user_input in test_inputs:
        response = bot.chat(user_input)
        print(f"用户: {user_input}")
        print(f"AI: {response}")
        print()
    
    print("=" * 30)
    print("现在你可以和机器人实时对话了！")
    # 取消下面一行的注释来启动交互式聊天
    # main()