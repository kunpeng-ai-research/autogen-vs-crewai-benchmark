#!/usr/bin/env python3
"""
生成公众号文章中的性能对比表格图片
"""

from PIL import Image, ImageDraw, ImageFont
import os

# 颜色
bg_color = (255, 255, 255)  # 白色背景
header_bg = (59, 130, 246)  # 蓝色表头
header_text = (255, 255, 255)
cell_bg = (248, 250, 252)  # 浅灰单元格
text_color = (15, 23, 42)  # 深蓝文字
accent_color = (59, 130, 246)  # 蓝色强调（快多少列）

def create_table_image(filename, data, col_widths, row_height=50):
    """创建表格图片"""
    # 计算总尺寸
    total_width = sum(col_widths)
    total_height = row_height * len(data)  # 表头+数据行
    
    img = Image.new('RGB', (total_width, total_height), color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # 尝试加载字体
    try:
        font_bold = ImageFont.truetype("msyh.ttc", 16)
        font_normal = ImageFont.truetype("msyh.ttc", 14)
    except:
        font_bold = ImageFont.load_default()
        font_normal = ImageFont.load_default()
    
    # 绘制每一行
    for row_idx, row in enumerate(data):
        y = row_idx * row_height
        
        # 绘制背景
        if row_idx == 0:
            # 表头
            draw.rectangle([0, y, total_width, y + row_height], fill=header_bg)
            text_color_use = header_text
            font_use = font_bold
        else:
            # 数据行（隔行变色）
            if row_idx % 2 == 1:
                draw.rectangle([0, y, total_width, y + row_height], fill=cell_bg)
            text_color_use = text_color
            font_use = font_normal
        
        # 绘制单元格
        x = 0
        for col_idx, (cell, width) in enumerate(zip(row, col_widths)):
            # 文本居中
            bbox = draw.textbbox((0, 0), cell, font=font_use)
            text_w = bbox[2] - bbox[0]
            text_h = bbox[3] - bbox[1]
            text_x = x + (width - text_w) // 2
            text_y = y + (row_height - text_h) // 2
            
            draw.text((text_x, text_y), cell, fill=text_color_use, font=font_use)
            
            # 绘制右边框
            draw.line([(x + width, y), (x + width, y + row_height)], fill=(200, 200, 200), width=1)
            x += width
        
        # 绘制底边框
        draw.line([(0, y + row_height), (total_width, y + row_height)], fill=(200, 200, 200), width=1)
    
    # 绘制表格边框
    draw.rectangle([0, 0, total_width, total_height], outline=(150, 150, 150), width=2)
    
    img.save(filename, 'PNG', quality=95)
    print(f"[OK] Table created: {filename} ({total_width}x{total_height})")

# 表格数据（从文章中提取的benchmark表格）
header = ["任务类型", "AutoGen", "CrewAI", "快多少"]
rows = [
    ["单Agent代码生成", "3轮 / 45.2s", "38.1s", "CrewAI快15.7%"],
    ["多Agent讨论", "12轮 / 182.5s", "N/A", "AutoGen唯一"],
    ["三步骤流水线", "15轮 / 238.6s", "94.3s", "CrewAI快60.5%"],
    ["复杂调试", "8轮 / 198.4s", "需重新kickoff", "AutoGen胜"],
    ["固定格式输出", "4轮 / 58.7s", "41.2s", "CrewAI快29.8%"],
    ["工具调用", "6轮 / 89.3s", "64.5s", "CrewAI快27.8%"],
    ["Token消耗", "12.3k", "8.1k", "CrewAI省34%"],
]

# 列宽（根据内容调整）
col_widths = [200, 180, 150, 170]

output_dir = "D:/openclaw_workspace/2026-03-31-autogen-vs-crewai/images"
create_table_image(
    f"{output_dir}/benchmark-table.png",
    [header] + rows,
    col_widths,
    row_height=50
)

print("[OK] Table generated successfully!")
