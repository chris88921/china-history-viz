#!/usr/bin/env python3
"""
为历史人物添加关系数据，并按50年为单位整理
"""

import json

# 人物关系定义（基于历史事实）
RELATIONS = {
    # 夏商周时期
    "大禹": {"relations": ["商汤", "周文王"], "relation_type": "先祖/禅让"},
    "商汤": {"relations": ["大禹", "商纣王", "周文王"], "relation_type": "灭夏立商/同为君主"},
    "商纣王": {"relations": ["商汤", "周武王", "周文王"], "relation_type": "被灭/灭商者"},
    "周文王": {"relations": ["商纣王", "周武王", "周公旦", "大禹"], "relation_type": "被囚/伐纣/父子/先祖"},
    "周武王": {"relations": ["商纣王", "周文王", "周公旦"], "relation_type": "灭商/父子"},
    "周公旦": {"relations": ["周文王", "周武王", "孔子"], "relation_type": "父子/兄弟/推崇"},

    # 春秋战国时期
    "孔子": {"relations": ["老子", "周公旦", "孟子", "颜回", "子贡"], "relation_type": "问礼/推崇/师徒/弟子"},
    "老子": {"relations": ["孔子"], "relation_type": "问礼"},
    "墨子": {"relations": ["孔子", "孟子", "庄子"], "relation_type": "对立/互相批评/思想流派"},
    "孟子": {"relations": ["孔子", "墨子", "庄子", "梁惠王", "齐宣王"], "relation_type": "师承/对立/游说君主"},
    "庄子": {"relations": ["老子", "孟子", "惠施"], "relation_type": "同道/互相辩论"},
    "韩非子": {"relations": ["商鞅", "秦始皇", "李斯", "老子"], "relation_type": "法家传承/君臣/同道"},
    "孙武": {"relations": ["孙膑", "伍子胥"], "relation_type": "同族/军事家"},
    "孙膑": {"relations": ["孙武", "庞涓", "田忌"], "relation_type": "同族/同学/对手"},
    "商鞅": {"relations": ["韩非子", "秦孝公", "李斯"], "relation_type": "法家/君臣/同事"},
    "秦始皇": {"relations": ["韩非子", "李斯", "商鞅", "秦孝公", "刘邦"], "relation_type": "采纳法家/君臣/先祖"},
    "李斯": {"relations": ["秦始皇", "韩非子", "商鞅", "赵高"], "relation_type": "君臣/同门/陷害"},

    # 秦汉时期
    "刘邦": {"relations": ["秦始皇", "项羽", "韩信", "张良", "萧何"], "relation_type": "灭秦/楚汉相争/君臣"},
    "项羽": {"relations": ["刘邦", "秦始皇", "范增", "虞姬"], "relation_type": "灭秦/楚汉相争/对手/主仆"},
    "韩信": {"relations": ["刘邦", "项羽", "张良", "萧何"], "relation_type": "君臣/对手/谋士"},
    "张良": {"relations": ["刘邦", "韩信", "秦始皇", "黄石公"], "relation_type": "君臣/刺秦/师徒"},
    "萧何": {"relations": ["刘邦", "韩信", "张良"], "relation_type": "君臣/月下追韩信"},
    "汉武帝": {"relations": ["刘邦", "司马迁", "张骞", "董仲舒", "卫青", "霍去病"], "relation_type": "君臣/派遣/罢黜百家"},
    "司马迁": {"relations": ["汉武帝", "孔子", "周公旦"], "relation_type": "侍奉/推崇"},
    "张骞": {"relations": ["汉武帝", "卫青", "霍去病"], "relation_type": "派遣/配合"},
    "王莽": {"relations": ["刘秀", "王政君"], "relation_type": "取代/被灭"},
    "刘秀": {"relations": ["王莽", "刘邦", "阴丽华"], "relation_type": "灭新/先祖/帝后"},
    "蔡伦": {"relations": ["张衡", "华佗"], "relation_type": "同时期发明家/医学家"},
    "张衡": {"relations": ["蔡伦", "华佗", "班固"], "relation_type": "同时期科学家"},
    "华佗": {"relations": ["张仲景", "曹操", "蔡伦", "张衡"], "relation_type": "同时期医学家/为曹操治病"},

    # 三国时期
    "曹操": {"relations": ["刘备", "孙权", "诸葛亮", "曹丕", "司马懿", "华佗"], "relation_type": "对手/君臣/同时代"},
    "刘备": {"relations": ["曹操", "孙权", "诸葛亮", "关羽", "张飞", "赵云"], "relation_type": "三顾茅庐/君臣/桃园结义"},
    "孙权": {"relations": ["曹操", "刘备", "周瑜", "陆逊", "孙武"], "relation_type": "联合/对峙/继承祖业"},
    "诸葛亮": {"relations": ["刘备", "曹操", "孙权", "周瑜", "司马懿", "姜维"], "relation_type": "辅佐/对手/联吴抗魏/徒弟"},
    "关羽": {"relations": ["刘备", "张飞", "曹操", "孙权", "诸葛亮"], "relation_type": "桃园结义/降曹/败走麦城"},
    "张飞": {"relations": ["刘备", "关羽", "曹操"], "relation_type": "桃园结义/兄弟"},
    "赵云": {"relations": ["刘备", "关羽", "张飞", "诸葛亮"], "relation_type": "君臣/五虎将"},
    "周瑜": {"relations": ["孙权", "诸葛亮", "鲁肃", "曹操"], "relation_type": "君臣/既生瑜何生亮"},
    "司马懿": {"relations": ["曹操", "诸葛亮", "曹丕", "司马炎"], "relation_type": "君臣/对手/后代篡魏"},
    "曹丕": {"relations": ["曹操", "司马懿", "曹植", "甄宓"], "relation_type": "父子/君臣/兄弟/帝后"},
    "司马炎": {"relations": ["司马懿", "曹操", "曹丕"], "relation_type": "祖孙/篡魏"},

    # 两晋南北朝
    "王羲之": {"relations": ["王献之", "谢安", "王羲之"], "relation_type": "父子/书法家"},
    "谢安": {"relations": ["王羲之", "恒温", "谢灵运"], "relation_type": "名士/对抗恒温"},
    "祖冲之": {"relations": ["张衡", "沈括"], "relation_type": "数学家传承"},

    # 隋唐时期
    "隋文帝": {"relations": ["隋炀帝", "杨坚", "李渊"], "relation_type": "父子/被取代/先祖"},
    "隋炀帝": {"relations": ["隋文帝", "李渊", "李世民", "宇文化及"], "relation_type": "父子/被灭/昏暴"},
    "唐太宗": {"relations": ["隋炀帝", "武则天", "魏征", "房玄龄", "杜如晦", "李建成", "玄武门"], "relation_type": "表叔/君臣/诤臣/夺位"},
    "武则天": {"relations": ["唐太宗", "唐高宗", "狄仁杰", "骆宾王"], "relation_type": "妃子/皇帝/知人善任/被批评"},
    "唐玄宗": {"relations": ["武则天", "杨贵妃", "李白", "杜甫", "安禄山", "李林甫"], "relation_type": "宠爱/皇室/沉迷/导致安史之乱"},
    "李白": {"relations": ["唐玄宗", "杜甫", "贺知章", "汪伦", "高力士"], "relation_type": "供奉翰林/友情/被放还"},
    "杜甫": {"relations": ["李白", "唐玄宗", "白居易", "李白"], "relation_type": "推崇/诗圣"},
    "白居易": {"relations": ["杜甫", "元稹", "韩愈", "琵琶行"], "relation_type": "新乐府/友人"},
    "魏征": {"relations": ["唐太宗", "李世民"], "relation_type": "君臣/诤臣"},
    "房玄龄": {"relations": ["唐太宗", "杜如晦", "李世民"], "relation_type": "君臣/房谋杜断"},
    "杜如晦": {"relations": ["唐太宗", "房玄龄", "李世民"], "relation_type": "君臣/房谋杜断"},
    "狄仁杰": {"relations": ["武则天", "李元芳"], "relation_type": "君臣/断案"},
    "杨贵妃": {"relations": ["唐玄宗", "李白", "安禄山", "杨玉环"], "relation_type": "宠爱/因李白诗闻名/乱伦/被赐死"},

    # 宋元时期
    "赵匡胤": {"relations": ["赵光义", "石守信", "杯酒释兵权"], "relation_type": "兄弟/夺位/集权"},
    "赵光义": {"relations": ["赵匡胤", "寇准", "澶渊之盟"], "relation_type": "兄弟/继位/辽宋关系"},
    "王安石": {"relations": ["苏轼", "司马光", "宋神宗", "宋哲宗", "柳永", "欧阳修"], "relation_type": "变法/对立/君臣/词友/师友"},
    "苏轼": {"relations": ["王安石", "司马光", "苏辙", "苏洵", "欧阳修", "李清照", "佛印"], "relation_type": "对立/师友/兄弟/文字狱/词友"},
    "苏辙": {"relations": ["苏轼", "苏洵", "欧阳修"], "relation_type": "兄弟/父子"},
    "沈括": {"relations": ["苏轼", "祖冲之", "沈括"], "relation_type": "科学/《梦溪笔谈》"},
    "毕昇": {"relations": ["沈括", "蔡伦"], "relation_type": "活字印刷/改进造纸"},
    "欧阳修": {"relations": ["苏轼", "苏洵", "苏辙", "王安石", "范仲淹"], "relation_type": "师友/古文运动"},
    "范仲淹": {"relations": ["欧阳修", "宋仁宗", "韩琦", "先天下之忧而忧"], "relation_type": "君臣/改革/战友"},
    "岳飞": {"relations": ["宋高宗", "秦桧", "韩世忠", "金兀术", "岳云"], "relation_type": "君臣/被陷害/抗金/对手"},
    "文天祥": {"relations": ["岳飞", "陆秀夫", "张世杰", "忽必烈"], "relation_type": "同样民族英雄/崖山/被俘"},
    "成吉思汗": {"relations": ["忽必烈", "丘处机", "札木合"], "relation_type": "子孙/问道/结义"},
    "忽必烈": {"relations": ["成吉思汗", "文天祥", "赵匡胤", "郭守敬"], "relation_type": "继承/灭宋/引进科技"},

    # 明清时期
    "朱元璋": {"relations": ["朱棣", "刘伯温", "徐达", "常遇春", "马皇后", "沈万三"], "relation_type": "父子/君臣/灭元/帝后/首富"},
    "朱棣": {"relations": ["朱元璋", "郑和", "解缙", "方孝孺", "永乐大典"], "relation_type": "篡位/派遣/编书/被灭十族"},
    "郑和": {"relations": ["朱棣", "成吉思汗", "忽必烈"], "relation_type": "派遣/继承航海传统"},
    "解缙": {"relations": ["朱棣", "方孝孺"], "relation_type": "编书/对比"},
    "方孝孺": {"relations": ["朱棣", "解缙"], "relation_type": "被灭十族"},
    "刘伯温": {"relations": ["朱元璋", "徐达", "常遇春", "张良"], "relation_type": "君臣/谋士/比作张良"},
    "徐达": {"relations": ["朱元璋", "刘伯温", "常遇春", "蓝玉"], "relation_type": "君臣/开国功臣"},
    "常遇春": {"relations": ["朱元璋", "徐达"], "relation_type": "君臣/开国功臣"},
    "李时珍": {"relations": ["华佗", "张仲景", "孙思邈"], "relation_type": "医学传承"},
    "朱厚照": {"relations": ["王阳明", "刘瑾", "宁王"], "relation_type": "君臣/太监乱政/平叛"},
    "王阳明": {"relations": ["朱厚照", "朱厚熜", "湛若水", "王畿"], "relation_type": "龙场悟道/心学/弟子"},
    "戚继光": {"relations": ["俞大猷", "胡宗宪", "徐渭"], "relation_type": "抗倭/同事"},
    "俞大猷": {"relations": ["戚继光", "胡宗宪"], "relation_type": "抗倭/同事"},
    "徐渭": {"relations": ["戚继光", "胡宗宪", "袁崇焕"], "relation_type": "军师/抗倭"},
    "康熙帝": {"relations": ["乾隆帝", "雍正帝", "鳌拜", "吴三桂", "郑成功", "曹雪芹"], "relation_type": "祖孙/君臣/平三藩/收台/著书"},
    "雍正帝": {"relations": ["康熙帝", "乾隆帝", "年羹尧", "隆科多", "八爷党"], "relation_type": "继位/君臣/清除政敌"},
    "乾隆帝": {"relations": ["康熙帝", "雍正帝", "和珅", "纪晓岚", "刘墉", "华盛顿"], "relation_type": "祖孙/君臣/贪官/清官/同时代西方"},
    "纪晓岚": {"relations": ["乾隆帝", "和珅", "刘墉", "华佗", "张仲景"], "relation_type": "君臣/与和珅关系/医学家传承"},
    "刘墉": {"relations": ["乾隆帝", "和珅", "纪晓岚"], "relation_type": "君臣/清官/与和珅关系"},
    "和珅": {"relations": ["乾隆帝", "纪晓岚", "刘墉", "嘉庆帝"], "relation_type": "君臣/贪官/被抄家"},
    "曹雪芹": {"relations": ["康熙帝", "乾隆帝", "脂砚斋", "敦诚", "敦敏"], "relation_type": "江宁织造/著作红楼梦"},
    "林则徐": {"relations": ["道光帝", "龚自珍", "魏源", "洪秀全", "关天培"], "relation_type": "君臣/友人/销烟/引发战争/抗英"},
    "龚自珍": {"relations": ["林则徐", "魏源", "康有为", "梁启超"], "relation_type": "友人/思想先驱"},
    "魏源": {"relations": ["林则徐", "龚自珍", "道光帝", "师夷长技以制夷"], "relation_type": "友人/师夷长技"},
    "洪秀全": {"relations": ["林则徐", "咸丰帝", "曾国藩", "杨秀清", "萧朝贵"], "relation_type": "太平天国/被镇压"},
    "曾国藩": {"relations": ["洪秀全", "李鸿章", "左宗棠", "慈禧", "胡林翼"], "relation_type": "镇压太平天国/师徒/君臣/洋务运动"},
    "李鸿章": {"relations": ["曾国藩", "左宗棠", "袁世凯", "慈禧", "明治维新"], "relation_type": "师徒/洋务运动/君臣/对比日本"},
    "左宗棠": {"relations": ["曾国藩", "李鸿章", "胡林翼", "收复新疆"], "relation_type": "湘军/收复新疆"},
    "袁世凯": {"relations": ["李鸿章", "光绪帝", "孙中山", "黎元洪", "徐世昌", "溥仪"], "relation_type": "继李鸿章/戊戌变法/逼退孙文/总统"},
    "孙中山": {"relations": ["袁世凯", "黄兴", "宋教仁", "陈少白", "陆皓东", "辛亥革命"], "relation_type": "总统/革命同志/辛亥革命"},
    "黄兴": {"relations": ["孙中山", "宋教仁", "陈天华", "华兴会"], "relation_type": "革命同志/黄兴创华兴会"},
    "宋教仁": {"relations": ["孙中山", "黄兴", "袁世凯", "国民党"], "relation_type": "革命同志/宋教仁案"},
    "梁启超": {"relations": ["康有为", "光绪帝", "慈禧", "谭嗣同", "袁世凯"], "relation_type": "师徒/戊戌变法/君主立宪"},
    "康有为": {"relations": ["梁启超", "光绪帝", "慈禧", "谭嗣同", "严复"], "relation_type": "师徒/戊戌变法/君主立宪"},
    "谭嗣同": {"relations": ["康有为", "梁启超", "光绪帝", "慈禧", "梁启超"], "relation_type": "戊戌六君子/杀身成仁"},
    "光绪帝": {"relations": ["慈禧", "康有为", "梁启超", "谭嗣同", "袁世凯", "溥仪"], "relation_type": "君臣/戊戌变法/被囚禁"},
    "慈禧": {"relations": ["光绪帝", "康有为", "梁启超", "曾国藩", "李鸿章", "溥仪", "咸丰帝"], "relation_type": "垂帘听政/反对变法/重用汉臣"},
    "溥仪": {"relations": ["慈禧", "光绪帝", "袁世凯", "日本", "新中国"], "relation_type": "末代皇帝/退位/成为公民"},
}

def get_era_by_year(year):
    """根据年份确定时代/50年区间"""
    year = int(year)
    if year < -1500:
        return "远古时期（公元前1500年前）"
    elif year < -1000:
        return "商周时期（-1500至-1000）"
    elif year < -500:
        return "春秋战国（-1000至-500）"
    elif year < 0:
        return "战国秦汉（-500至0）"
    elif year < 500:
        return "两汉魏晋（0至500）"
    elif year < 1000:
        return "南北朝隋唐（500至1000）"
    elif year < 1500:
        return "宋元时期（1000至1500）"
    elif year < 1900:
        return "明清时期（1500至1900）"
    else:
        return "近代现代（1900至今）"

def get_50year_period(year):
    """获取50年时期标识"""
    year = int(year)
    if year < 0:
        sign = "前"
        abs_year = abs(year)
    else:
        sign = ""
        abs_year = year

    start = (abs_year // 50) * 50
    end = start + 49
    if year < 0:
        return f"约{start}-{end}年（战国以前）"
    elif year < 500:
        return f"约{start}-{end}年（秦汉魏晋）"
    elif year < 1000:
        return f"约{start}-{end}年（南北朝隋唐）"
    elif year < 1500:
        return f"约{start}-{end}年（宋元）"
    elif year < 1900:
        return f"约{start}-{end}年（明清）"
    else:
        return f"约{start}-{end}年（近代）"

def main():
    with open('data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 为每个人物添加关系和朝代信息
    for figure in data['figures']:
        name = figure['name']
        birth = figure.get('birth', 0)

        # 添加50年时期
        figure['period_50y'] = get_50year_period(birth)

        # 添加时代标签
        figure['era'] = get_era_by_year(birth)

        # 添加关系
        if name in RELATIONS:
            figure['related_figures'] = RELATIONS[name]['relations']
            figure['relation_desc'] = RELATIONS[name]['relation_type']
        else:
            figure['related_figures'] = []
            figure['relation_desc'] = ""

    # 保存更新后的数据
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    print("人物关系和朝代信息已添加！")
    print(f"更新了 {len(data['figures'])} 个人物")

    # 打印按50年分组的人物统计
    periods = {}
    for figure in data['figures']:
        period = figure['period_50y']
        if period not in periods:
            periods[period] = []
        periods[period].append(figure['name'])

    print("\n=== 按50年时期分组的人物 ===")
    for period, names in sorted(periods.items()):
        print(f"\n{period}:")
        for name in names:
            print(f"  - {name}")

if __name__ == '__main__':
    main()