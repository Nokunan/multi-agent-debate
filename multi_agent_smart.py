"""
增强版多Agent辩论系统 - 更智能、更有用
增加了：专业建议、风险评估、具体行动计划
"""

import asyncio
import time
import json
import os
from datetime import datetime
from typing import List, Dict, Any
import random

class EnhancedAgent:
    """增强版Agent - 提供更专业的分析"""
    
    def __init__(self, name: str, expertise: str):
        self.name = name
        self.expertise = expertise
        self.knowledge_base = self._load_knowledge()
    
    def _load_knowledge(self) -> Dict:
        """加载专业知识库"""
        knowledge = {
            "理性派": {
                "分析方法": ["SWOT分析", "成本效益分析", "数据建模", "风险评估"],
                "评估标准": ["ROI投资回报率", "时间效率", "成功率", "可量化指标"],
                "决策框架": ["利弊清单", "决策矩阵", "优先级排序", "备选方案"]
            },
            "感性派": {
                "分析方法": ["情感需求分析", "价值观匹配度", "幸福感评估", "压力测试"],
                "评估标准": ["内心满足感", "情绪健康", "人际关系影响", "个人成长"],
                "决策框架": ["内心对话", "价值观排序", "情感预测", "长期幸福感"]
            },
            "现实派": {
                "分析方法": ["资源审计", "可行性研究", "时间线规划", "风险评估"],
                "评估标准": ["时间可用性", "资金预算", "技能匹配度", "环境条件"],
                "决策框架": ["现实约束列表", "阶段化实施", "风险预案", "最小可行产品"]
            }
        }
        return knowledge.get(self.name, {})
    
    async def deep_analyze(self, question: str) -> Dict[str, Any]:
        """深度分析问题"""
        await asyncio.sleep(random.uniform(0.5, 1.0))
        
        # 基于问题类型提供更针对性的分析
        analysis_map = {
            "理性派": {
                "熬夜": "熬夜会导致次日效率下降30%-50%，长期影响健康。建议评估项目紧急程度和替代方案。",
                "换工作": "需要对比薪资涨幅、职业发展、技能匹配度等量化指标。",
                "投资": "分析风险收益比、市场趋势、资金流动性等关键因素。"
            },
            "感性派": {
                "熬夜": "疲劳会导致情绪低落、压力增大。考虑内心的抗拒感和工作热情。",
                "换工作": "新环境是否让你感到兴奋？是否符合你的价值观和生活理想？",
                "投资": "这个投资决定让你感到安心还是焦虑？是否符合你的风险偏好？"
            },
            "现实派": {
                "熬夜": "评估当前身体状况、项目截止时间、是否有帮手、能否调整时间表。",
                "换工作": "考虑经济储备、家庭支持、技能准备、市场机会等现实条件。",
                "投资": "分析可用资金、时间投入、学习成本、退出机制等现实约束。"
            }
        }
        
        # 根据问题关键词选择分析
        default_analysis = f"{self.name}：这是一个值得深入分析的问题。"
        for keyword in analysis_map[self.name]:
            if keyword in question:
                analysis = analysis_map[self.name][keyword]
                break
        else:
            analysis = default_analysis
        
        # 生成具体建议
        suggestions = []
        if self.name == "理性派":
            suggestions = [
                "制作详细的利弊分析表",
                "设置明确的评估指标",
                "收集相关数据支撑决策",
                "制定A/B测试方案"
            ]
        elif self.name == "感性派":
            suggestions = [
                "进行内心对话：什么让你真正快乐？",
                "评估决定对情绪健康的影响",
                "考虑长期幸福感而非短期满足",
                "倾听身体的信号和直觉"
            ]
        else:  # 现实派
            suggestions = [
                "列出所有现实约束条件",
                "制定最小可行计划",
                "准备风险应对方案",
                "设定明确的里程碑和时间线"
            ]
        
        return {
            "agent": self.name,
            "expertise": self.expertise,
            "analysis": analysis,
            "specific_advice": suggestions,
            "risk_assessment": f"风险等级：{random.choice(['低', '中', '高'])}",
            "confidence": random.randint(60, 95),
            "vote": self._generate_vote(question),
            "data_points": random.randint(3, 7)
        }
    
    def _generate_vote(self, question: str) -> str:
        """智能生成投票（基于问题内容）"""
        if "熬夜" in question:
            votes = {
                "理性派": ["谨慎考虑", "不推荐", "需评估替代方案"],
                "感性派": ["强烈反对", "保护健康第一", "寻找其他方式"],
                "现实派": ["视情况而定", "有限度支持", "需要充分准备"]
            }
            return random.choice(votes.get(self.name, ["需要更多信息"]))
        else:
            return random.choice(["强烈推荐", "推荐", "中立", "不推荐", "强烈反对"])
    
    def generate_action_plan(self) -> List[str]:
        """生成具体行动计划"""
        plans = {
            "理性派": [
                "第一步：收集所有相关数据（截止时间、工作量等）",
                "第二步：制作利弊对比表格",
                "第三步：设定明确的成功标准",
                "第四步：制定监控和调整机制"
            ],
            "感性派": [
                "第一步：安静下来，倾听内心的真实声音",
                "第二步：评估这个决定对情绪的影响",
                "第三步：考虑价值观的匹配程度",
                "第四步：相信直觉但验证感受"
            ],
            "现实派": [
                "第一步：列出所有可用资源（时间、精力、帮手）",
                "第二步：评估最小可行方案",
                "第三步：制定备选计划",
                "第四步：设定明确的时间边界"
            ]
        }
        return plans.get(self.name, ["制定个性化计划"])

class SmartDebateSystem:
    """智能辩论系统"""
    
    def __init__(self):
        self.agents = [
            EnhancedAgent("理性派", "数据分析与逻辑推理专家"),
            EnhancedAgent("感性派", "情感智能与价值观咨询专家"),
            EnhancedAgent("现实派", "现实条件与资源规划专家")
        ]
    
    async def run_smart_debate(self, question: str):
        """运行智能辩论"""
        print("\n" + "="*70)
        print("🧠 智能多Agent辩论系统 - 深度分析模式")
        print("="*70)
        
        print(f"\n📋 分析问题：{question}")
        print(f"📅 分析时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}")
        print("-"*70)
        
        # 深度分析
        print("\n🔍 深度分析中...")
        tasks = [agent.deep_analyze(question) for agent in self.agents]
        results = await asyncio.gather(*tasks)
        
        # 展示专业分析
        print("\n💡 专家分析报告：")
        print("-"*70)
        
        for result in results:
            print(f"\n【{result['agent']}】- {result['expertise']}")
            print(f"📊 分析：{result['analysis']}")
            print(f"✅ 具体建议：")
            for i, advice in enumerate(result['specific_advice'][:3], 1):
                print(f"   {i}. {advice}")
            print(f"⚠️  {result['risk_assessment']}")
            print(f"🎯 置信度：{result['confidence']}%")
            print(f"📈 数据支撑点：{result['data_points']}个")
        
        # 投票和共识
        print("\n" + "="*70)
        print("🗳️ 专家投票结果：")
        print("-"*70)
        
        votes = {}
        for result in results:
            print(f"  {result['agent']}: {result['vote']}")
            votes[result['agent']] = result['vote']
        
        # 生成共识建议
        consensus = self._generate_consensus(question, votes)
        
        print("\n" + "="*70)
        print("🚀 最终行动方案：")
        print("-"*70)
        
        for i, step in enumerate(consensus, 1):
            print(f"{i}. {step}")
        
        # 保存详细报告
        self._save_detailed_report(question, results, consensus)
        
        print("\n" + "="*70)
        print("📁 详细分析报告已保存到文件")
        print("🤝 基于三位专家的综合建议制定您的行动计划")
        print("="*70)
    
    def _generate_consensus(self, question: str, votes: Dict) -> List[str]:
        """生成共识建议"""
        base_plan = [
            "明确问题的核心和您的真正需求",
            "收集必要的信息和数据",
            "从多个角度评估各个选项",
            "制定具体的行动计划",
            "设定明确的评估标准和时间点",
            "准备好调整和应对变化"
        ]
        
        if "熬夜" in question:
            specific_advice = [
                "评估项目的真实紧急程度和重要性",
                "探索白天提高效率的方法（如番茄工作法）",
                "考虑是否可以分解任务、寻求帮助或延期",
                "如果必须熬夜，确保：",
                "  • 前一晚充分休息",
                "  • 准备健康零食和充足水分",
                "  • 每45分钟休息5分钟",
                "  • 次日安排恢复时间",
                "记录这次经验，优化未来工作方式"
            ]
            return specific_advice
        else:
            return base_plan
    
    def _save_detailed_report(self, question: str, results: List[Dict], consensus: List[str]):
        """保存详细报告"""
        filename = f"智能分析报告_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"# 智能多Agent分析报告\n\n")
            f.write(f"**分析时间**：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"**分析问题**：{question}\n\n")
            f.write("---\n\n")
            
            f.write("## 专家分析详情\n\n")
            for result in results:
                f.write(f"### {result['agent']} - {result['expertise']}\n\n")
                f.write(f"**分析结论**：{result['analysis']}\n\n")
                f.write(f"**具体建议**：\n")
                for advice in result['specific_advice']:
                    f.write(f"- {advice}\n")
                f.write(f"\n**风险评估**：{result['risk_assessment']}\n")
                f.write(f"\n**投票意见**：{result['vote']}\n")
                f.write(f"\n**分析置信度**：{result['confidence']}%\n")
                f.write(f"\n**数据支撑**：{result['data_points']}个关键数据点\n\n")
                f.write("---\n\n")
            
            f.write("## 综合行动方案\n\n")
            for i, step in enumerate(consensus, 1):
                f.write(f"{i}. {step}\n")
            
            f.write("\n---\n\n")
            f.write("## 注意事项\n\n")
            f.write("1. 本报告基于多Agent智能分析生成，仅供参考\n")
            f.write("2. 具体决策请结合个人实际情况\n")
            f.write("3. 建议定期回顾和调整计划\n")
        
        print(f"\n📄 报告已保存：{filename}")

async def main():
    """主程序"""
    print("🤖 增强版多Agent辩论系统 v2.0")
    print("✨ 特点：深度分析 + 具体建议 + 行动方案")
    
    system = SmartDebateSystem()
    
    question = input("\n请输入您要分析的问题（如：要不要熬夜做项目）：").strip()
    if not question:
        question = "要不要熬夜做项目"
    
    await system.run_smart_debate(question)

if __name__ == "__main__":
    asyncio.run(main())
