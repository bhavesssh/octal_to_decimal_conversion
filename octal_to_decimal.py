def convert_octal_to_decimal(octal_str:str)->int:
    if len(octal_str)==0:
        raise ValueError("length of octal string is zero hence cannot convert into decimal")
    decimal_val = 0
    for char in octal_str:
        if char not in "01234567":
            raise ValueError("we can not convert  because there is other character is also with 0 and 7")
        decimal_val = decimal_val *8 +int (char)
        
    return decimal_val

if __name__ == "__main__":
    try:
        octal_str = str(input("Enter a octal number: "))
        decimal_val:int = convert_octal_to_decimal(octal_str)
        print(decimal_val)
    except ValueError as e:
        print(type(e).__name__)
        print(str(e))