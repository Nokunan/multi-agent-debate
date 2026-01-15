import os

print("=" * 60)
print("MultiAgent Hackathon 2025 - 参赛项目")
print("=" * 60)
print("\n当前目录：", os.getcwd())
print("\n项目文件清单：")
for file in os.listdir("."):
    print(f"  * {file}")

print("\n已成功创建多个OpenAgents Agent配置文件：")
yaml_files = [f for f in os.listdir(".") if f.endswith(".yaml")]
for i, file in enumerate(yaml_files, 1):
    print(f"  {i}. {file}")

print("\n项目目标：通过多Agent协作解决选择困难问题")
print("\n技术架构：")
print("  * OpenAgents框架")
print("  * 智谱GLM-4模型")
print("  * 多Agent协作辩论")
print("\n创新点：多个不同视角的Agent协作决策")
print("\n项目状态：已完成Agent配置和代码架构")
print("=" * 60)