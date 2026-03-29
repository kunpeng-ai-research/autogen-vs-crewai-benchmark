#!/usr/bin/env python3
"""
生成博客封面图（AutoGen vs CrewAI）
尺寸: 1200×630 (博客), 900×383 (公众号)
"""

from PIL import Image, ImageDraw, ImageFont
import os

# 颜色方案
bg_color = (15, 23, 42)  # 深蓝背景
accent_color = (59, 130, 246)  # 蓝色高亮
text_primary = (255, 255, 255)  # 白色文字
text_secondary = (148, 163, 184)  # 灰色次要文字

def create_cover(size, filename, title_zh, title_en=None, subtitle=None):
    """创建封面图"""
    img = Image.new('RGB', size, color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # 加载字体（使用系统字体）
    try:
        title_font = ImageFont.truetype("msyh.ttc", 48 if size[0]==1200 else 28)
        subtitle_font = ImageFont.truetype("msyh.ttc", 24 if size[0]==1200 else 14)
        small_font = ImageFont.truetype("msyh.ttc", 18 if size[0]==1200 else 10)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    # 绘制装饰元素（左侧色块）
    accent_width = size[0] // 8
    draw.rectangle([0, 0, accent_width, size[1]], fill=accent_color)
    
    # 绘制标题（中文）
    y = size[1] // 2 - 80 if size[0]==1200 else size[1] // 2 - 40
    draw.text((accent_width + 40, y), title_zh, font=title_font, fill=text_primary)
    
    # 绘制英文标题（如果有）
    if title_en:
        y_en = y + 60 if size[0]==1200 else y + 30
        draw.text((accent_width + 40, y_en), title_en, font=subtitle_font, fill=text_secondary)
    
    # 绘制副标题/品牌
    if subtitle:
        y_sub = y + 120 if size[0]==1200 else y + 60
        draw.text((accent_width + 40, y_sub), subtitle, font=small_font, fill=accent_color)
    
    # 右下角品牌标识
    brand_text = "鲲鹏AI探索局"
    draw.text((size[0] - 200, size[1] - 40), brand_text, font=small_font, fill=text_secondary)
    
    # 保存
    img.save(filename, 'PNG', quality=95)
    print(f"✅ 创建成功: {filename} ({size[0]}×{size[1]})")

# 创建封面
output_dir = "D:/openclaw_workspace/2026-03-31-autogen-vs-crewai/images"

# 博客中文封面 (1200×630)
create_cover(
    (1200, 630),
    f"{output_dir}/cover-zh.png",
    title_zh="AutoGen vs CrewAI",
    title_en="2026 Ultimate Comparison Guide",
    subtitle="多Agent框架选型指南 · 鲲鹏AI探索局"
)

# 博客英文封面 (1200×630)
create_cover(
    (1200, 630),
    f"{output_dir}/cover-en.png",
    title_zh="AutoGen vs CrewAI",
    title_en="2026 Ultimate Comparison Guide",
    subtitle="Multi-Agent Framework Selection · Kunpeng AI Lab"
)

# 公众号封面 (900×383)
create_cover(
    (900, 383),
    f"{output_dir}/wechat-cover.png",
    title_zh="AutoGen vs CrewAI",
    title_en="2026终极对比",
    subtitle="多Agent框架选型指南"
)

print("🎉 所有封面图生成完成！")
