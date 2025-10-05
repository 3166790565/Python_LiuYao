import datetime

# 定义六十四卦对应的名称
gua_dict = {
    ('乾', '乾'): '乾为天',
    ('乾', '兑'): '天泽履',
    ('乾', '离'): '天火同人',
    ('乾', '震'): '天雷无妄',
    ('乾', '巽'): '天风姤',
    ('乾', '坎'): '天水讼',
    ('乾', '艮'): '天地否',
    ('乾', '坤'): '天地泰',
    ('兑', '乾'): '泽天夬',
    ('兑', '兑'): '兑为泽',
    ('兑', '离'): '泽火革',
    ('兑', '震'): '泽雷随',
    ('兑', '巽'): '泽风大过',
    ('兑', '坎'): '泽水困',
    ('兑', '艮'): '泽山咸',
    ('兑', '坤'): '泽地萃',
    ('离', '乾'): '火天大有',
    ('离', '兑'): '火泽睽',
    ('离', '离'): '离为火',
    ('离', '震'): '火雷噬嗑',
    ('离', '巽'): '火风鼎',
    ('离', '坎'): '火水未济',
    ('离', '艮'): '火山旅',
    ('离', '坤'): '火地晋',
    ('震', '乾'): '雷天大壮',
    ('震', '兑'): '雷泽归妹',
    ('震', '离'): '雷火丰',
    ('震', '震'): '震为雷',
    ('震', '巽'): '雷风恒',
    ('震', '坎'): '雷水解',
    ('震', '艮'): '雷山小过',
    ('震', '坤'): '雷地豫',
    ('巽', '乾'): '风天小畜',
    ('巽', '兑'): '风泽中孚',
    ('巽', '离'): '风火家人',
    ('巽', '震'): '风雷益',
    ('巽', '巽'): '巽为风',
    ('巽', '坎'): '风水涣',
    ('巽', '艮'): '风山渐',
    ('巽', '坤'): '风地观',
    ('坎', '乾'): '水天需',
    ('坎', '兑'): '水泽节',
    ('坎', '离'): '水火既济',
    ('坎', '震'): '水雷屯',
    ('坎', '巽'): '水风井',
    ('坎', '坎'): '坎为水',
    ('坎', '艮'): '水山蹇',
    ('坎', '坤'): '水地比',
    ('艮', '乾'): '山天大畜',
    ('艮', '兑'): '山泽损',
    ('艮', '离'): '山火贲',
    ('艮', '震'): '山雷颐',
    ('艮', '巽'): '山风蛊',
    ('艮', '坎'): '山水蒙',
    ('艮', '艮'): '艮为山',
    ('艮', '坤'): '山地剥',
    ('坤', '乾'): '地天泰',
    ('坤', '兑'): '地泽临',
    ('坤', '离'): '地火明夷',
    ('坤', '震'): '地雷复',
    ('坤', '巽'): '地风升',
    ('坤', '坎'): '地水师',
    ('坤', '艮'): '地山谦',
    ('坤', '坤'): '坤为地'
}


def get_current_shichen_number():
    """获取当前时辰数"""

    # 获取当前小时（24小时制）
    now = datetime.datetime.now()
    hour = now.hour

    # 计算时辰编号（1-12）
    shichen_num = (hour + 1) // 2 % 12 + 1

    # 时辰名称与编号映射
    shichen_names = {
        1: "子", 2: "丑", 3: "寅", 4: "卯", 5: "辰", 6: "巳",
        7: "午", 8: "未", 9: "申", 10: "酉", 11: "戌", 12: "亥"
    }

    return shichen_num


def number2BaGua(number):
    '''将数字转换为八卦'''

    # 定义八卦对应的数字
    bagua_dict = {
        1: '乾',
        2: '兑',
        3: '离',
        4: '震',
        5: '巽',
        6: '坎',
        7: '艮',
        8: '坤'
    }
    
    # 处理数字为0的情况，在周易中通常将0视为6
    if number == 0:
        number = 6
    
    # 确保数字在1-8范围内
    if number < 1 or number > 8:
        number = number % 8
        if number == 0:
            number = 8
    
    return bagua_dict[number]

def getGuaName(shangGua, xiaGua):
    '''根据上下卦获取六十四卦名称'''
    
    return gua_dict.get((shangGua, xiaGua), '未知卦象')


def getBianGua(original_gua_name, yao_number):
    '''
    根据六十四卦卦名和变爻数，输出变卦卦名
    
    参数:
        original_gua_name: 原卦名，如'乾为天'
        yao_number: 变爻数，范围1-6，从下往上数
    
    返回:
        变卦卦名
    '''
    # 创建卦名到上下卦的映射字典
    gua_to_bagua = {}
    for shang, xia in gua_dict.keys():
        gua_to_bagua[gua_dict[(shang, xia)]] = (shang, xia)
    
    # 检查原卦名是否存在
    if original_gua_name not in gua_to_bagua:
        return '未知卦象'
    
    # 检查变爻数是否在有效范围内
    if yao_number < 1 or yao_number > 6:
        return '变爻数必须在1到6之间'
    
    # 获取原卦的上下卦
    original_shang, original_xia = gua_to_bagua[original_gua_name]
    
    # 八卦的阴阳爻表示（这里使用二进制表示，1代表阳爻，0代表阴爻）
    bagua_binary = {
        '乾': [1, 1, 1],  # 乾卦：☰
        '兑': [1, 1, 0],  # 兑卦：☱
        '离': [1, 0, 1],  # 离卦：☲
        '震': [1, 0, 0],  # 震卦：☳
        '巽': [0, 1, 1],  # 巽卦：☴
        '坎': [0, 1, 0],  # 坎卦：☵
        '艮': [0, 0, 1],  # 艮卦：☶
        '坤': [0, 0, 0]   # 坤卦：☷
    }
    
    # 二进制到八卦的映射
    binary_to_bagua = {tuple(v): k for k, v in bagua_binary.items()}
    
    # 复制原卦的二进制表示
    shang_binary = bagua_binary[original_shang].copy()
    xia_binary = bagua_binary[original_xia].copy()
    
    # 根据变爻数确定需要改变的爻位
    # 爻数1-3对应下卦的下中上爻，爻数4-6对应上卦的下中上爻
    if yao_number <= 3:
        # 改变下卦的对应爻位（0代表最下面的爻）
        xia_binary[yao_number - 1] = 1 - xia_binary[yao_number - 1]
    else:
        # 改变上卦的对应爻位
        shang_binary[yao_number - 4] = 1 - shang_binary[yao_number - 4]
    
    # 获取变卦的上下卦
    new_shang = binary_to_bagua[tuple(shang_binary)]
    new_xia = binary_to_bagua[tuple(xia_binary)]
    
    # 返回变卦的名称
    return getGuaName(new_shang, new_xia)

