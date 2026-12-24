"""统计文本文件字数：python count_words.py 文件.txt"""
import sys
text = open(sys.argv[1], encoding='utf-8').read()
print('总字符', len(text), '汉字', sum(1 for c in text if '\u4e00' <= c <= '\u9fff'))
