#!/usr/bin/env python3
"""
生成公众号配图：架构对比图和决策树
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_architecture_diagram(filename):
    """创建架构对比图"""
    width, height = 800, 500
    img = Image.new('RGB', (width, height), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    try:
        font_title = ImageFont.truetype("msyh.ttc", 24)
        font_subtitle = ImageFont.truetype("msyh.ttc", 18)
        font_normal = ImageFont.truetype("msyh.ttc", 14)
    except:
        font_title = ImageFont.load_default()
        font_subtitle = ImageFont.load_default()
        font_normal = ImageFont.load_default()
    
    # 左侧：AutoGen
    draw.rectangle([20, 50, 240, 450], fill=(239, 246, 255), outline=(59, 130, 246), width=2)
    draw.text((80, 70), "AutoGen", font=font_title, fill=(15, 23, 42))
    draw.text((50, 110), "对话驱动", font=font_subtitle, fill=(59, 130, 246))
    
    components = [
        "UserProxyAgent",
        "AssistantAgent",
        "GroupChat",
        "自动协商",
        "Human-in-loop"
    ]
    y = 160
    for comp in components:
        draw.rectangle([40, y, 220, y+40], fill=(255, 255, 255), outline=(200, 200, 200))
        draw.text((60, y+12), comp, font=font_normal, fill=(15, 23, 42))
        y += 50
    
    # 中间箭头
    draw.text((280, 220), "vs", font=font_title, fill=(148, 163, 184))
    draw.line([(240, 250), (280, 250)], fill=(200, 200, 200), width=2)
    draw.polygon([(240, 245), (250, 250), (240, 255)], fill=(200, 200, 200))
    draw.line([(280, 250), (320, 250)], fill=(200, 200, 200))
    draw.polygon([(320, 245), (310, 250), (320, 255)], fill=(200, 200, 200))
    
    # 右侧：CrewAI
    draw.rectangle([480, 50, 700, 450], fill=(239, 246, 255), outline=(16, 185, 129), width=2)
    draw.text((540, 70), "CrewAI", font=font_title, fill=(15, 23, 42))
    draw.text((510, 110), "角色驱动", font=font_subtitle, fill=(16, 185, 129))
    
    components2 = [
        "Agent (role+goal)",
        "Task (with context)",
        "Process.sequential",
        "任务流水线",
        "可预测输出"
    ]
    y = 160
    for comp in components2:
        draw.rectangle([500, y, 680, y+40], fill=(255, 255, 255), outline=(200, 200, 200))
        draw.text((520, y+12), comp, font=font_normal, fill=(15, 23, 42))
        y += 50
    
    # 底部说明
    draw.text((200, 480), "AutoGen: 灵活对话 | CrewAI: 稳定流程", font=font_normal, fill=(148, 163, 184))
    
    img.save(filename, 'PNG', quality=95)
    print(f"[OK] Architecture diagram: {filename}")

def create_decision_tree(filename):
    """创建决策树图"""
    width, height = 700, 600
    img = Image.new('RGB', (width, height), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    try:
        font_title = ImageFont.truetype("msyh.ttc", 28)
        font_question = ImageFont.truetype("msyh.ttc", 20)
        font_option = ImageFont.truetype("msyh.ttc", 16)
        font_result = ImageFont.truetype("msyh.ttc", 18)
    except:
        font_title = ImageFont.load_default()
        font_question = ImageFont.load_default()
        font_option = ImageFont.load_default()
        font_result = ImageFont.load_default()
    
    # 标题
    draw.text((200, 30), "选型决策树", font=font_title, fill=(15, 23, 42))
    
    # 问题框
    draw.rectangle([100, 100, 600, 180], fill=(239, 246, 255), outline=(59, 130, 246), width=3)
    draw.text((150, 130), "你的主要需求？", font=font_question, fill=(15, 23, 42))
    
    # 选项和结果
    options = [
        ("需要多轮自由讨论、backtrack？", 230, 200, "AutoGen", (16, 185, 129)),
        ("是固定流水线（A→B→C）？", 230, 300, "CrewAI", (59, 130, 246)),
        ("需要频繁Human介入？", 230, 400, "AutoGen", (16, 185, 129)),
        ("追求稳定输出、成本低？", 230, 500, "CrewAI", (59, 130, 246)),
    ]
    
    for question, x, y, result, color in options:
        # 问题框
        draw.rectangle([x, y, x+300, y+60], fill=(248, 250, 252), outline=(200, 200, 200))
        draw.text((x+20, y+20), question, font=font_option, fill=(15, 23, 42))
        
        # 箭头
        draw.line([(x+150, y+60), (x+150, y+90)], fill=(150, 150, 150), width=2)
        draw.polygon([(x+140, y+80), (x+150, y+90), (x+160, y+80)], fill=(150, 150, 150))
        
        # 结果框
        draw.rectangle([x+50, y+90, x+250, y+130], fill=(color), outline=color)
        text_color = (255, 255, 255)
        draw.text((x+100, y+105), result, font=font_result, fill=text_color)
    
    # 底部提示
    draw.text((150, 560), "提示：两个都试一下（2-3小时demo），用真实场景对比再决定", font=font_option, fill=(148, 163, 184))
    
    img.save(filename, 'PNG', quality=95)
    print(f"[OK] Decision tree: {filename}")

# 生成图片
output_dir = "D:/openclaw_workspace/2026-03-31-autogen-vs-crewai/images"
create_architecture_diagram(f"{output_dir}/architecture.png")
create_decision_tree(f"{output_dir}/decision-tree.png")

print("[SUCCESS] All images generated!")
