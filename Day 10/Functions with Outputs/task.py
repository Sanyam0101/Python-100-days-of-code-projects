def format_name(f_name,l_name):
    format_text = f_name.title()
    format_text1 = l_name.title()
    return f"{format_text} {format_text1}"

print(format_name("AnGeLa", "YU"))


def function_1(text):
    return text + text


def function_2(text):
    return text.title()


output = function_2(function_1("hello"))
print(output)