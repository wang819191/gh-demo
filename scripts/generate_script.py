def build_hook(product):
    return f"你是不是也遇到过{product}的问题？"


def build_body(product, price):
    return f"{product}，只要{price}元。今天讲三个卖点。"


def build_cta():
    return "点击下方链接，马上抢购。"


def generate_script(product, price):
    lines = [
        "【钩子】",
        build_hook(product),
        "",
        "【正文】",
        build_body(product, price),
        "",
        "【行动号召】",
        build_cta(),
    ]
    return "\n".join(lines)


def main():
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--product", required=True)
    parser.add_argument("--price", type=float, required=True)
    args = parser.parse_args()
    print(generate_script(args.product, args.price))


if __name__ == "__main__":
    main()
