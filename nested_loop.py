if __name__ == "__main__":
    calc = 0; even_num = 0; odd_num = 0

    for x in range(6, 16):
        if x % 2 == 0:
            even_num = x
            continue

        for y in range(5, 15):
            if y % 2 != 0:
                odd_num = y
                calc = even_num + odd_num
                print(f"{even_num} + {odd_num} = {calc}")
