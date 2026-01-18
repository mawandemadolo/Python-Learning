if __name__ == "__main__":

    s = "attachments/olympics.txt"
    f = open(s, 'r')
    lines = f.readlines()

    for line in lines[:10]:
        print(line)
    f.close()

    print()
    print("----------")
    print()

    file_name = "attachments/school_prompt3.txt"
    with open(file_name, 'w') as file:
        for num in range(0, 20):
            file.write(str(num))
            file.write("\n")

    print("Done writing to a file!")

    with open(file_name, "r") as f:
        content = f.read()
    expected_content = "0\n1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n11\n12\n13\n14\n15\n16\n17\n18\n19\n"
    assert content == expected_content

