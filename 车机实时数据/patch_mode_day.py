# -*- coding: utf-8 -*-
"""
日间模式适配补齐（改 mode.js）
==================================================================
问题：mode.js 覆盖了 .bg-dark-* 但漏了页面里实际在用的其它暗色类，
      于是日间模式下「深底 + 深字」= 看不见。最典型是「关于我们」的
      SYSTEM SCALE 横幅（bg-gray-700 + text-white→深色）。

本补丁做两件事：
  ① 提高正文灰阶对比度（text-gray-500/600 在 #FFFFFF 上原先只有 3.6:1，低于 AA 4.5:1）
  ② 补齐漏掉的暗底类，把它们在日间模式下改成浅底
幂等：靠唯一锚点替换 + 存在性检查。
"""
import io
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

M = r'E:\！！！高职比赛\车机实时数据\mode.js'
t = io.open(M, encoding='utf-8').read()
orig = t
n = 0

# ---------- ① 提高灰阶对比度 ----------
gray_fix = [
    ('.text-gray-500 { color: #7C8798 !important; }', '.text-gray-500 { color: #55606F !important; }'),
    ('.text-gray-600 { color: #8A94A3 !important; }', '.text-gray-600 { color: #64707F !important; }'),
]
for a, b in gray_fix:
    if a in t:
        t = t.replace(a, b, 1); n += 1
        print(u'  [1] 对比度: %s -> %s' % (a.split('color:')[1].strip(), b.split('color:')[1].strip()))
    elif b in t:
        print(u'  [1] 已修过: %s' % b.split('color:')[1].strip())
    else:
        print(u'  [1] ✗ 没找到 %s' % a)

# ---------- ② 补齐漏掉的暗底类 ----------
EXTRA = [
    ('.bg-gray-700', '#E9EDF3'),
    ('.bg-gray-500', '#EEF1F5'),
    ('.bg-gray-600', '#E9EDF3'),
    ('.bg-gray-800', '#E4E9F0'),
    ('.bg-gray-900', '#DDE3EC'),
    ('.bg-slate-700', '#E9EDF3'),
    ('.bg-slate-800', '#E4E9F0'),
    ('.bg-slate-900', '#DDE3EC'),
]
BLOCK_TAG = '/* CX-DAY-EXTRA */'
if BLOCK_TAG in t:
    print(u'  [2] 补充规则已存在，跳过')
else:
    extra_css = [BLOCK_TAG]
    for sel, col in EXTRA:
        extra_css.append('html[data-cx-mode="day"] %s { background-color: %s !important; }' % (sel, col))
    # 有色提示面板：日间用浅色底，不要深色半透明
    tint = [
        ('.bg-blue-900\\/30', 'rgba(59,130,246,.10)'),
        ('.bg-green-900\\/30', 'rgba(34,197,94,.10)'),
        ('.bg-yellow-900\\/30', 'rgba(234,179,8,.12)'),
        ('.bg-red-900\\/30', 'rgba(239,68,68,.10)'),
        ('.bg-blue-900', '#DBEAFE'),
        ('.bg-gray-900\\/50', 'rgba(15,23,42,.06)'),
    ]
    for sel, col in tint:
        extra_css.append('html[data-cx-mode="day"] %s { background-color: %s !important; }' % (sel, col))
    lines = ',\n    '.join("'%s'" % c for c in extra_css)
    # 追加到规则数组末尾：找最后一条 'html[data-cx-mode="day"] ...' 那一行，在其后插入
    pat = re.compile(r"(\n\s*'html\[data-cx-mode=\"day\"\][^\n]*',)(?![\s\S]*\n\s*'html\[data-cx-mode=\"day\"\])")
    m = pat.search(t)
    if m:
        t = t[:m.end()] + ',\n    ' + lines + t[m.end():]
        n += 1
        print(u'  [2] 已追加 %d 条日间补充规则' % len(extra_css))
    else:
        print(u'  [2] ✗ 定位不到规则数组末尾')

if n == 0:
    print(u'\n  ✗ 无改动，不写盘')
    raise SystemExit(1)

io.open(M, 'w', encoding='utf-8').write(t)
print(u'\n  mode.js %d -> %d 字符，改动 %d 处' % (len(orig), len(t), n))

# 回读
t2 = io.open(M, encoding='utf-8').read()
print(u'  回读:')
for k in ('#55606F', '#64707F', BLOCK_TAG, 'bg-gray-700', 'bg-blue-900'):
    print(u'    %-16s %s' % (k, u'✓ 在' if k in t2 else u'✗ 不在'))
