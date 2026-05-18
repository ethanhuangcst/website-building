#!/usr/bin/env python3
# Fix truncated tw.sdd.trial.1.md - replace broken base64 image with proper ending

filepath = 'pages/tw.sdd.trial.1.md'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

marker = '<img style="display: block; margin: 12px 0;" src="data:image/png;base64'
idx = content.find(marker)

print(f'Found base64 img at position: {idx}')
print(f'File total length: {len(content)}')

before_img = content[:idx]
print(f'Content before img ends with: ...{repr(before_img[-80:])}')

new_ending = '''<img class="alignnone size-full wp-image-4787" style="display: block; margin: 12px 0;" src="https://2study.ai/wp-content/uploads/2026/05/800x600.web_.app_.jpg" alt="" width="800" height="600" />

</div>
<div style="text-align: left; margin-top: 24px; padding-top: 16px; border-top: 1px solid #e5e5ea;"><a style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #f5f5f7; color: #6b7280; border-radius: 6px; text-decoration: none; font-size: 14px; font-weight: 500;" href="#tool-prep">↑ 回到頂部</a></div>
[/vc_column_text][/vc_tta_section][/vc_tta_tabs][/vc_column][/vc_row]'''

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(before_img + new_ending)

print(f'File fixed! New length: {len(before_img + new_ending)}')
print('Done.')
