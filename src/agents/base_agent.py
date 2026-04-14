"""
基Agent。
整个流程中涉及到多个Agent的交互，BaseAgent作为所有Agent的基类，定义Agent的基本属性和方法。
"""

from agents import Agent

class BaseAgent(Agent):
    """各个智能体支持国内模型适配接入，不同智能体可以配置不同的模型，因为有些功能对模型的要求不同。"""
    ...