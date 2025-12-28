from textnode import TextNode, TextType

def main():
    new_node = TextNode("This is some text", TextType.LINK, "https://www.boot.dev")
    print(new_node.__repr__())

main()
