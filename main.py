# -*- coding: utf-8 -*-
# @Time    : 2024/6/28 16:20
# @File    : main.py

from Tools import *
from Yao import *

if __name__ == '__main__':
    number = input("请输入任意位数的纯数字：")
    
    # 判断输入的是否为纯数字
    if not number.isdigit():
        print("错误：请输入纯数字！")
        exit(1)
    
    # 判断输入的位数是奇数还是偶数
    if len(number) % 2 == 0:
        # 偶数则取出前半部分的总和与后半部分的总和
        first_half = number[:len(number)//2]
        second_half = number[len(number)//2:]
        first_half = sum([int(i) for i in first_half])
        second_half = sum([int(i) for i in second_half])
    else:
        # 奇数则前半部分取总位数-1的部分的加数和，后半部分取总位数+1的部分的加数和
        first_half = number[:len(number)//2]
        second_half = number[len(number)//2:]
        first_half = sum([int(i) for i in first_half])
        second_half = sum([int(i) for i in second_half])

    # 判断上下卦是否超过6
    if first_half > 6:
        first_half = first_half % 6
    if second_half > 6:
        second_half = second_half % 6

    ShangGua = number2BaGua(first_half)
    XiaGua = number2BaGua(second_half)


    # 判断动爻,利用输入数字的总和加上时辰数
    total_sum = sum([int(i) for i in number]) + get_current_shichen_number()
    # 确保动爻数在1-6之间
    if total_sum > 6 :
        total_sum = total_sum % 6
        # 如果取模后为0，设为6
        if total_sum == 0:
            total_sum = 6
    
    BianGua = getBianGua(getGuaName(ShangGua, XiaGua), total_sum)

    print(f"上卦：{ShangGua}，下卦：{XiaGua}")
    print(f"六十四卦名称为：{getGuaName(ShangGua, XiaGua)}， 变爻数为：{total_sum}， 变卦为：{BianGua}" )
    print(f"本卦的爻位图像为：")
    print(getGuaImage(getGuaName(ShangGua, XiaGua)))
    print(f"变卦的爻位图像为：")
    print(getGuaImage(BianGua))
