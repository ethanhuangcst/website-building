import re
import base64
import os
from pathlib import Path

# 使用Path处理路径
base_path = Path('/Users/ethanhuang/Documents/Ethan\'s Workspace/4. Work/4.0. Marketting/4.0.0 Websites/2study.ai/code/')

# 读取文件
input_file = base_path / 'pages' / 'sdd.trial.1.md'
with open(input_file, 'r', encoding='utf-8') as f:
    content = f.read()

# 提取base64数据
match = re.search(r'data:image/png;base64,([A-Za-z0-9+/=]+)', content)
if match:
    base64_data = match.group(1)
    # 解码并保存
    image_data = base64.b64decode(base64_data)
    
    # 确保images目录存在
    images_dir = base_path / 'images'
    images_dir.mkdir(exist_ok=True)
    
    output_file = images_dir / 'db.test.png'
    with open(output_file, 'wb') as f:
        f.write(image_data)
    print(f'图片已保存为 {output_file}')
    print(f'文件大小: {len(image_data)} bytes')
else:
    print('未找到base64图片')