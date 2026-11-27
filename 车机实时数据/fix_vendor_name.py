# -*- coding: utf-8 -*-
"""
移除「关于我们」里的厂商指名（对外交付材料硬规则）
==================================================================
原文：
  一支把真实车机数据做进诊断系统的三人团队。我们不满足于演示级的数据 ——
  系统自立项起就直接接入国汽智联「智能网联汽车技术平台」，用真车、真总线、
  真传感器打磨每一处诊断逻辑。

改后（★ 事实不变，只是不再指名 ★）：
  ……系统自立项起就直接接入实训平台的整车 CAN 总线与 ROS 域控，用真车、
  真总线、真传感器打磨每一处诊断逻辑。

幂等：改过一次后再跑会提示"已处理"。
"""
import io
import sys

sys.stdout.reconfigure(encoding='utf-8')

P = r'E:\！！！高职比赛\新能源汽车智能检测系统-1.0版.html'
t = io.open(P, encoding='utf-8').read()
orig = t

OLD = (u'系统自立项起就<strong class="text-primary-500">直接接入国汽智联'
       u'「智能网联汽车技术平台」</strong>，')
NEW = (u'系统自立项起就<strong class="text-primary-500">直接接入实训平台的'
       u'整车 CAN 总线与 ROS 域控</strong>，')

if u'国汽' not in t:
    print(u'  已无「国汽」字样，无需处理')
elif OLD in t:
    t = t.replace(OLD, NEW, 1)
    io.open(P, 'w', encoding='utf-8').write(t)
    print(u'  ✓ 已替换厂商指名')
else:
    print(u'  ✗ 没匹配到原文，人工确认一下')
    raise SystemExit(1)

t2 = io.open(P, encoding='utf-8').read()
print(u'  回读:')
for k in (u'国汽', u'智能网联汽车技术平台', u'实训平台的整车 CAN 总线与 ROS 域控'):
    c = t2.count(k)
    print(u'    %-30s %s' % (k, (u'✓ 已无' if c == 0 else u'仍有 %d 处 ✗' % c) if k != u'实训平台的整车 CAN 总线与 ROS 域控' else (u'✓ 在' if c else u'✗ 不在')))
print(u'  页面 %d -> %d 字符' % (len(orig), len(t2)))
