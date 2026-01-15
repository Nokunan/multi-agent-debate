"""
Multi-Agent Hackathon 2025 参赛项目
多Agent辩论系统 - 选择困难症终结者
完全独立版本，不需要OpenAgents命令行工具
"""

import asyncio
import time
import json
import os
from datetime import datetime
from typing import List, Dict, Any
import random

print("=" * 70)
print("🤖 Multi-Agent 辩论系统 - 选择困难症终结者")
print("🏆 Multi-Agent Hackathon 2025 参赛项目")
print("=" * 70)

class Agent:
    """AI Agent基类"""
    def __init__(self, name: str, role: str, personality: str):
        self.name = name
        self.role = role
        self.personality = personality
        self.votes = []
        
    def introduce(self) -> str:
        """Agent自我介绍"""
        return f"我是{self.name}，{self.role}。我的特点是{self.personality}"
    
    async def analyze(self, question: str) -> Dict[str, Any]:
        """分析问题并返回结果"""
        # 模拟思考时间
        await asyncio.sleep(random.uniform(0.3, 0.8))
        
        # 基于Agent角色的不同分析逻辑
        analyses = {
            "理性派": [
                f"从逻辑角度分析'{question}'：首先需要收集数据，进行SWOT分析。",
                f"针对'{question}'：建议制作利弊对比表格，量化评估各个选项。",
                f"关于'{question}'：理性决策应基于客观事实而非主观感受。"
            ],
            "感性派": [
                f"从情感角度看待'{question}'：最重要的是内心的真实感受。",
                f"对于'{question}'：你的价值观和情感需求应该被优先考虑。",
                f"关于'{question}'：跟随你的直觉，它往往知道什么最适合你。"
            ],
            "现实派": [
                f"从现实角度评估'{question}'：需要考虑时间、金钱、资源等约束。",
                f"针对'{question}'：可行性是最关键的评估标准。",
                f"关于'{question}'：在现实条件下寻找最优解决方案。"
            ]
        }
        
        analysis = random.choice(analyses.get(self.name, ["这是一个需要深入思考的问题。"]))
        
        # 生成建议
        suggestions = {
            "理性派": ["收集更多数据", "进行成本效益分析", "制定详细计划"],
            "感性派": ["倾听内心声音", "考虑情感需求", "尊重个人价值观"],
            "现实派": ["评估可用资源", "考虑时间限制", "准备备选方案"]
        }
        
        return {
            "agent": self.name,
            "role": self.role,
            "analysis": analysis,
            "suggestions": suggestions.get(self.name, []),
            "vote": random.choice(["强烈赞成", "赞成", "中立", "反对"]),
            "timestamp": datetime.now().strftime("%H:%M:%S")
        }

class DebateSystem:
    """多Agent辩论系统"""
    def __init__(self):
        # 创建三个不同角色的Agent
        self.agents = [
            Agent("理性派", "逻辑数据分析专家", "客观、冷静、注重事实"),
            Agent("感性派", "情感价值观咨询专家", "富有同理心、关注感受"),
            Agent("现实派", "现实条件规划专家", "务实、注重可行性")
        ]
        self.debate_history = []
        
    def display_agents(self):
        """展示所有Agent信息"""
        print("\n👥 辩论委员会成员：")
        print("-" * 40)
        for agent in self.agents:
            print(f"  • {agent.introduce()}")
        print("-" * 40)
    
    async def conduct_debate(self, question: str):
        """进行辩论"""
        print(f"\n📝 辩论主题：{question}")
        print("=" * 60)
        print("\n🎤 第一轮：各自陈述观点")
        print("-" * 40)
        
        # 并行收集所有Agent的分析
        tasks = [agent.analyze(question) for agent in self.agents]
        results = await asyncio.gather(*tasks)
        
        # 展示分析结果
        for result in results:
            print(f"\n【{result['agent']}】发言：")
            print(f"  {result['analysis']}")
            print(f"  建议：{', '.join(result['suggestions'][:2])}")
            self.debate_history.append(result)
            time.sleep(0.3)
        
        print("\n" + "-" * 40)
        print("🤔 第二轮：互相回应")
        
        # 模拟Agent间的互动
        interactions = [
            "理性派回应感性派：\"我理解情感的重要性，但数据能提供更可靠的依据。\"",
            "感性派回应理性派：\"数据很重要，但最终决定应该让人感到幸福和满足。\"",
            "现实派总结：\"我们需要在理想和现实之间找到平衡点。\""
        ]
        
        for interaction in interactions:
            print(f"\n  {interaction}")
            time.sleep(0.3)
        
        return results
    
    def display_results(self, results: List[Dict]):
        """展示辩论结果"""
        print("\n" + "=" * 60)
        print("📊 投票结果")
        print("-" * 40)
        
        votes = {}
        for result in results:
            vote = result['vote']
            print(f"  {result['agent']}: {vote}")
            votes[result['agent']] = vote
        
        print("\n📈 统计：")
        vote_counts = {"强烈赞成": 0, "赞成": 0, "中立": 0, "反对": 0}
        for vote in votes.values():
            if vote in vote_counts:
                vote_counts[vote] += 1
        
        for vote_type, count in vote_counts.items():
            if count > 0:
                print(f"  {vote_type}: {'█' * count * 3} ({count}票)")
        
        print("\n💡 最终建议：")
        print("  1. 理性分析：收集数据，制作利弊对比表")
        print("  2. 情感考虑：倾听内心真实的声音")
        print("  3. 现实评估：在可用资源内制定可行计划")
        print("  4. 行动方案：从小处开始，逐步调整")
        
        # 保存结果
        self.save_results(results)
    
    def save_results(self, results: List[Dict]):
        """保存辩论结果到文件"""
        filename = f"辩论记录_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write("多Agent辩论系统 - 选择困难症终结者\n")
            f.write("=" * 60 + "\n\n")
            
            f.write("辩论结果报告\n")
            f.write(f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            for result in results:
                f.write(f"【{result['agent']}】\n")
                f.write(f"角色：{result['role']}\n")
                f.write(f"分析：{result['analysis']}\n")
                f.write(f"建议：{', '.join(result['suggestions'])}\n")
                f.write(f"投票：{result['vote']}\n")
                f.write(f"时间：{result['timestamp']}\n")
                f.write("-" * 40 + "\n")
            
            f.write("\n综合建议：\n")
            f.write("1. 多角度全面分析问题\n")
            f.write("2. 平衡理性、情感和现实因素\n")
            f.write("3. 制定灵活可调整的行动计划\n")
        
        print(f"\n✅ 详细报告已保存到：{filename}")

async def main():
    """主程序"""
    # 创建辩论系统
    system = DebateSystem()
    
    # 展示系统信息
    print("\n🔧 系统信息：")
    print(f"  • Python版本：{sys.version.split()[0]}")
    print(f"  • Agent数量：{len(system.agents)}")
    print(f"  • 当前时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # 展示所有Agent
    system.display_agents()
    
    # 获取问题
    print("\n💭 请输入您纠结的问题（示例：该不该辞职创业？）")
    question = input("问题：").strip()
    
    if not question:
        question = "该不该接受一份薪资更高但需要经常加班的工作？"
        print(f"使用示例问题：{question}")
    
    # 进行辩论
    print("\n⚙️ 正在启动多Agent辩论系统...")
    time.sleep(1)
    
    results = await system.conduct_debate(question)
    
    # 展示结果
    system.display_results(results)
    
    print("\n" + "=" * 70)
    print("🎉 辩论完成！感谢使用多Agent辩论系统")
    print("🤝 希望这些分析能帮助您做出更好的决定！")
    print("=" * 70)

if __name__ == "__main__":
    import sys
    asyncio.run(main())
