import heapq


class HuffmanNode:
    """哈夫曼树节点类"""

    def __init__(self, char=None, weight=0):
        self.char = char  # 字符（仅叶子节点有值）

        self.weight = weight  # 权值

        self.left = None  # 左子节点

        self.right = None  # 右子节点
    def __lt__(self, other):
        return self.weight < other.weight

def huffman_encoding(char_weights):
    heap = []
    # 将键加入heap中
    for char, weight in char_weights.items():
        node = HuffmanNode(char, weight)
        heapq.heappush(heap, node)
    # 取最小两个成左右子树，得中间结点
    while len(heap) > 1:
        left_node = heapq.heappop(heap)
        right_node = heapq.heappop(heap)
        merge_node = HuffmanNode(weight=left_node.weight + right_node.weight)  # 中间结点是没有char值的
        merge_node.left = left_node
        merge_node.right = right_node
        heapq.heappush(heap, merge_node)
    huffman_code = {}

    def traverse(node, current_code):
        if node is None:
            return
        if node.char is not None:
            huffman_code[node.char] = current_code
            return
        traverse(node.left, current_code + '0')
        traverse(node.right, current_code + '1')

    root = heapq.heappop(heap) if heap else None  # 取heap剩下的唯一权重值
    traverse(root, '')
    return huffman_code

def calculate_wpl(huffman_code,char_weights):
    sum=0
    for char,weight in char_weights.items():
        weight_sum=weight*(len(huffman_code[char]))
        sum+=weight_sum
    return sum
if __name__ == "__main__":

    test_cases = [

        # (char_weights, 预期WPL)

        ({'a': 5, 'b': 9, 'c': 12, 'd': 13, 'e': 16, 'f': 45}, 224),  # 经典示例

        ({'x': 1, 'y': 2, 'z': 3}, 9),  # 3个字符

        ({'A': 10}, {'A': ''})  # 单字符（编码为空）

    ]

    pass_count = 0

    for idx, (char_weights, expected_wpl) in enumerate(test_cases, 1):

        codes = huffman_encoding(char_weights)#哈夫曼编码

        actual_wpl = calculate_wpl(codes, char_weights)

        # 单字符特殊处理

        if len(char_weights) == 1:

            is_pass = list(codes.values())[0] == ''

        else:

            is_pass = actual_wpl == expected_wpl

        pass_count += 1 if is_pass else 0

        print(f"测试用例{idx}：{'通过' if is_pass else '失败'}")

        print(f"  字符权值：{char_weights}")

        print(f"  哈夫曼编码：{codes}")

        print(f"  预期WPL：{expected_wpl}，实际WPL：{actual_wpl}\n")

    print(f"测试总结：{pass_count}/{len(test_cases)} 用例通过")