"""批量重命名文件夹里的照片：python rename_photos.py 文件夹 前缀"""
import sys, os
folder = sys.argv[1] if len(sys.argv) > 1 else '.'
prefix = sys.argv[2] if len(sys.argv) > 2 else 'photo'
exts = ('.jpg', '.jpeg', '.png', '.webp')
files = sorted(f for f in os.listdir(folder) if f.lower().endswith(exts))
for i, f in enumerate(files, 1):
    ext = os.path.splitext(f)[1].lower()
    os.rename(os.path.join(folder, f), os.path.join(folder, f'{prefix}_{i:03d}{ext}'))
print(f'重命名了 {len(files)} 张')
