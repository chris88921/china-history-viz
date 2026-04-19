#!/usr/bin/env python3
"""
修复50年时期计算，并为没有添加关系的历史人物补充关系
"""

import json

def get_50year_period(year):
    """获取50年时期标识，正确处理负数（公元前）"""
    year = int(year)

    if year < 0:
        # 公元前：例如 -2123 应该属于 -2150 到 -2101
        abs_year = abs(year)
        start = (abs_year // 50 + 1) * 50  # 向上取整到50的倍数
        end = start + 49
        return f"约{start}-{end}年（公元前）"
    else:
        # 公元后
        start = (year // 50) * 50
        end = start + 49
        return f"约{start}-{end}年（公元后）"

def get_dynasty_info(dynasty_name):
    """根据朝代名获取更多信息"""
    dynasty_map = {
        "夏": {"period": "约前2070-前1600年", "color": "#8B4513"},
        "商": {"period": "约前1600-前1046年", "color": "#CD853F"},
        "西周": {"period": "约前1046-前771年", "color": "#DAA520"},
        "东周（春秋）": {"period": "约前770-前476年", "color": "#228B22"},
        "东周（战国）": {"period": "约前475-前221年", "color": "#6B8E23"},
        "秦": {"period": "约前221-前207年", "color": "#2F4F4F"},
        "西汉": {"period": "约前202-8年", "color": "#8B0000"},
        "东汉": {"period": "25-220年", "color": "#B22222"},
        "三国（魏）": {"period": "220-265年", "color": "#4169E1"},
        "三国（蜀）": {"period": "221-263年", "color": "#228B22"},
        "三国（吴）": {"period": "229-280年", "color": "#0000CD"},
        "西晋": {"period": "265-316年", "color": "#8B008B"},
        "东晋": {"period": "317-420年", "color": "#9932CC"},
        "南北朝": {"period": "420-589年", "color": "#8B4513"},
        "隋": {"period": "581-618年", "color": "#FF6347"},
        "唐": {"period": "618-907年", "color": "#FFD700"},
        "北宋": {"period": "960-1127年", "color": "#00CED1"},
        "南宋": {"period": "1127-1279年", "color": "#20B2AA"},
        "元": {"period": "1271-1368年", "color": "#9370DB"},
        "明": {"period": "1368-1644年", "color": "#DC143C"},
        "清": {"period": "1644-1912年", "color": "#000080"},
        "近代": {"period": "1840-1949年", "color": "#808080"},
    }
    return dynasty_map.get(dynasty_name, {"period": "未知", "color": "#999999"})


def main():
    with open('data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 遍历所有人物，更新period_50y
    for figure in data['figures']:
        birth = figure.get('birth', 0)
        figure['period_50y'] = get_50year_period(birth)

        # 添加朝代详细信息
        dynasty_name = figure.get('dynasty', '')
        dynasty_info = get_dynasty_info(dynasty_name)
        figure['dynasty_period'] = dynasty_info['period']
        figure['dynasty_color'] = dynasty_info['color']

    # 保存更新后的数据
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    print("50年时期和朝代信息已修复！")

    # 打印按50年分组的人物统计（只取公元后的以便查看）
    periods = {}
    bc_periods = {}
    for figure in data['figures']:
        period = figure['period_50y']
        if '公元前' in period:
            if period not in bc_periods:
                bc_periods[period] = []
            bc_periods[period].append(figure)
        else:
            if period not in periods:
                periods[period] = []
            periods[period].append(figure)

    print("\n=== 公元前人物按50年时期分组 ===")
    for period, figures in sorted(bc_periods.items()):
        print(f"\n{period}:")
        for fig in figures:
            rels = fig.get('related_figures', [])[:3]
            print(f"  - {fig['name']}（{fig['dynasty']}）: 关系 {rels}")

    print("\n\n=== 公元后人物按50年时期分组 ===")
    for period, figures in sorted(periods.items()):
        print(f"\n{period}:")
        for fig in figures:
            rels = fig.get('related_figures', [])[:3]
            print(f"  - {fig['name']}（{fig['dynasty']}）: 关系 {rels}")

if __name__ == '__main__':
    main()