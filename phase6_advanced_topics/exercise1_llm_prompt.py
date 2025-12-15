"""
练习1: 大语言模型和提示工程

目标：
1. 理解大语言模型的基本使用方法
2. 学会设计有效的提示词
3. 掌握提示工程的基本技巧

任务：
1. 使用HuggingFace Transformers库与预训练模型交互
2. 设计不同类型的提示词并观察效果
3. 实现简单的提示工程技巧
"""

# 注意：此练习需要安装transformers和torch库
# pip install transformers torch

try:
    from transformers import pipeline, set_seed
    import torch
except ImportError:
    print("请先安装必要的库:")
    print("pip install transformers torch")
    exit(1)

class PromptEngineeringDemo:
    def __init__(self):
        print("初始化语言模型...")
        # 初始化文本生成管道
        # 注意：首次运行会下载模型，可能需要一些时间
        self.generator = pipeline('text-generation', 
                                 model='gpt2', 
                                 tokenizer='gpt2')
        
    def basic_prompt(self, prompt, max_length=50):
        """基础提示"""
        set_seed(42)  # 确保结果可重现
        results = self.generator(prompt, 
                                max_length=max_length, 
                                num_return_sequences=1,
                                truncation=True)
        return results[0]['generated_text']
    
    def zero_shot_prompt(self, task_description, input_text):
        """零样本提示"""
        prompt = f"{task_description}\n\n{input_text}\n\n答案:"
        return self.basic_prompt(prompt)
    
    def few_shot_prompt(self, examples, test_input):
        """少样本提示"""
        prompt = "示例:\n"
        for example in examples:
            prompt += f"输入: {example['input']}\n输出: {example['output']}\n\n"
        prompt += f"现在请处理以下输入:\n输入: {test_input}\n输出:"
        return self.basic_prompt(prompt, max_length=100)
    
    def chain_of_thought_prompt(self, problem):
        """思维链提示"""
        prompt = f"""问题: {problem}
让我们一步步思考来解决这个问题:
1) 首先，我们需要理解问题是什么
2) 然后，考虑解决这个问题的方法
3) 最后，给出详细的解答步骤

解答:"""
        return self.basic_prompt(prompt, max_length=150)
    
    def role_prompt(self, role, task):
        """角色提示"""
        prompt = f"""你是一个{role}。请用你的专业知识回答以下问题:
{task}

请给出详细而专业的回答:"""
        return self.basic_prompt(prompt, max_length=150)

def main():
    """主函数"""
    # 初始化演示类
    demo = PromptEngineeringDemo()
    
    print("=== 大语言模型和提示工程演示 ===\n")
    
    # 1. 基础提示
    print("1. 基础提示:")
    prompt = "人工智能是"
    result = demo.basic_prompt(prompt)
    print(f"提示: {prompt}")
    print(f"生成: {result}\n")
    
    # 2. 零样本提示
    print("2. 零样本提示:")
    task_desc = "将英文翻译成中文"
    input_text = "Artificial Intelligence is a wonderful field."
    result = demo.zero_shot_prompt(task_desc, input_text)
    print(f"任务: {task_desc}")
    print(f"输入: {input_text}")
    print(f"输出: {result}\n")
    
    # 3. 少样本提示
    print("3. 少样本提示:")
    examples = [
        {"input": "猫在哪里？", "output": "猫在沙发上。"},
        {"input": "书放在哪儿？", "output": "书在桌子上。"}
    ]
    test_input = "杯子在哪里？"
    result = demo.few_shot_prompt(examples, test_input)
    print(f"示例: {examples}")
    print(f"测试输入: {test_input}")
    print(f"生成输出: {result}\n")
    
    # 4. 思维链提示
    print("4. 思维链提示:")
    problem = "如果一个农场有20只鸡和10只兔子，总共有多少条腿？"
    result = demo.chain_of_thought_prompt(problem)
    print(f"问题: {problem}")
    print(f"解答: {result}\n")
    
    # 5. 角色提示
    print("5. 角色提示:")
    role = "经验丰富的数据科学家"
    task = "解释什么是过拟合以及如何防止它"
    result = demo.role_prompt(role, task)
    print(f"角色: {role}")
    print(f"任务: {task}")
    print(f"回答: {result}\n")

# 提示工程最佳实践示例
def prompt_engineering_best_practices():
    """提示工程最佳实践"""
    practices = """
提示工程最佳实践:

1. 明确具体
   - 好: "总结以下文章，不超过100字"
   - 差: "总结这个东西"

2. 提供上下文
   - 包含相关的背景信息
   - 指定目标受众

3. 使用示例
   - 提供输入/输出示例帮助模型理解任务
   - 示例应该清晰且相关

4. 分步指导
   - 对于复杂任务，分解为多个步骤
   - 使用编号或项目符号

5. 指定格式
   - 明确要求输出格式
   - 如："用JSON格式回答"或"列出3个要点"

6. 迭代优化
   - 测试不同版本的提示
   - 根据结果调整提示词

7. 使用分隔符
   - 使用```、"""等分隔符标识不同部分
   - 有助于模型更好理解结构
    """
    
    print(practices)

if __name__ == "__main__":
    # 运行演示
    main()
    
    # 显示最佳实践
    print("=" * 50)
    prompt_engineering_best_practices()
    
    print("\n=== 练习任务 ===")
    print("1. 尝试使用不同的预训练模型（如EleutherAI/gpt-j-6B）")
    print("2. 设计针对特定任务的提示模板")
    print("3. 实现一个简单的提示优化工具")