import sys
import Pyro4


@Pyro4.expose
class ChainNode:

    def __init__(self, name, next_node):
        self.name = name
        self.next_node = next_node

    def process(self, message):
        if self.name in message:
            return message + [f"Chain completed at {self.name}"]

        message.append(self.name)

        if self.next_node == "1":
            return message + ["Emergency chain completed"]

        next_service = Pyro4.Proxy(
            f"PYRONAME:emergency.chain.{self.next_node}"
        )

        return next_service.process(message)


def main():
    if len(sys.argv) != 2:
        print("Usage: python pyro_chain_server.py 1|2|3")
        return

    current = sys.argv[1]

    next_node = {
        "1": "2",
        "2": "3",
        "3": "1"
    }

    if current not in next_node:
        print("Node must be 1, 2, or 3.")
        return

    daemon = Pyro4.Daemon()
    nameserver = Pyro4.locateNS()

    node = ChainNode(current, next_node[current])
    uri = daemon.register(node)

    nameserver.register(f"emergency.chain.{current}", uri)

    print(f"[Chain Node {current}] Started.")
    daemon.requestLoop()


if __name__ == "__main__":
    main()
