import Pyro4


def main():
    first_node = Pyro4.Proxy("PYRONAME:emergency.chain.1")

    result = first_node.process(
        ["Emergency alert from Harbor District"]
    )

    print("[Chain Client] Message forwarding result:")
    for step in result:
        print("->", step)


if __name__ == "__main__":
    main()
