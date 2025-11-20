# Consider int val=0xCAFE; Write expressions using bitwise operators that do the following:
# 1. test if at least three of last four bits (LSB) are on
# 2. reverse the byte order (i.e., produce val=0xFECA)
# 3. rotate four bits (i.e., produce val=0xECAF)

val = 0xCAFE
lsb4 = val & 0xF
three_on = (bin(lsb4).count("1") >= 3)

rev = ((val & 0xFF) << 8) | ((val >> 8) & 0xFF)

rot = ((val << 4) & 0xFFFF) | (val >> 12)

print(hex(three_on), hex(rev), hex(rot))
