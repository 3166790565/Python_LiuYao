YinYang_list = [ "阴", "阳" ]

# 定义八卦的爻位表示（从下到上）
BaGua_list = [
    # 乾卦：☰
    [YinYang_list[1], YinYang_list[1], YinYang_list[1]],
    # 兑卦：☱
    [YinYang_list[1], YinYang_list[1], YinYang_list[0]],
    # 离卦：☲
    [YinYang_list[1], YinYang_list[0], YinYang_list[1]],
    # 震卦：☳
    [YinYang_list[1], YinYang_list[0], YinYang_list[0]],
    # 巽卦：☴
    [YinYang_list[0], YinYang_list[1], YinYang_list[1]],
    # 坎卦：☵
    [YinYang_list[0], YinYang_list[1], YinYang_list[0]],
    # 艮卦：☶
    [YinYang_list[0], YinYang_list[0], YinYang_list[1]],
    # 坤卦：☷
    [YinYang_list[0], YinYang_list[0], YinYang_list[0]]
]

# 八卦名称列表，与BaGua_list顺序对应
BaGua_names = ['乾', '兑', '离', '震', '巽', '坎', '艮', '坤']

# 从Tools模块导入gua_dict字典
try:
    from Tools import gua_dict
    # 创建卦名到上下卦的映射
    gua_name_to_bagua = {}
    for shang, xia in gua_dict.keys():
        gua_name_to_bagua[gua_dict[(shang, xia)]] = (shang, xia)
except ImportError:
    # 如果无法导入Tools模块，创建一个默认的映射
    gua_name_to_bagua = {
        '乾为天': ('乾', '乾'),
        '坤为地': ('坤', '坤'),
        # 其他卦名的映射可以根据需要添加
    }

def getGuaImage(gua_name):
    '''
    根据64卦卦名，输出对应的爻位图像
    
    参数:
        gua_name: 64卦卦名，如'乾为天'
    
    返回:
        字符串，表示卦象的爻位图像
    '''
    # 检查卦名是否存在
    if gua_name not in gua_name_to_bagua:
        return f'错误：未找到卦名 "{gua_name}" 的对应卦象'
    
    # 获取上下卦
    shang_gua, xia_gua = gua_name_to_bagua[gua_name]
    
    # 查找上下卦在八卦列表中的索引
    try:
        shang_index = BaGua_names.index(shang_gua)
        xia_index = BaGua_names.index(xia_gua)
    except ValueError:
        return f'错误：未找到卦象 "{shang_gua}" 或 "{xia_gua}" 的对应爻位表示'
    
    # 获取上下卦的爻位表示
    shang_yao = BaGua_list[shang_index]
    xia_yao = BaGua_list[xia_index]
    
    # 合并上下卦的爻位表示，上卦在上，下卦在下
    # 注意：爻位是从下到上排列的，所以需要反转顺序
    full_yao = xia_yao[::-1] + shang_yao[::-1]
    
    # 生成爻位图像字符串
    image = f'=== {gua_name} ===\n'
    for i, yao in enumerate(full_yao, 1):
        # 爻位从下到上编号为1-6
        image += f'第{i}爻: {yao}\n'
    
    # 也可以添加符号表示
    image += '\n符号表示:\n'
    # 上卦符号
    for yao in shang_yao[::-1]:
        image += '---\n' if yao == YinYang_list[1] else '- -\n'
    image += '=====\n'  # 分隔线
    # 下卦符号
    for yao in xia_yao[::-1]:
        image += '---\n' if yao == YinYang_list[1] else '- -\n'
    
    return image.strip()