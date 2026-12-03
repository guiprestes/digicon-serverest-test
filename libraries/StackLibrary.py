from robot.api.deco import keyword, library
from robot.api import logger
from robot.api.exceptions import Failure
import html


@library
class StackLibrary:

    ROBOT_LIBRARY_SCOPE = 'TEST'        ## poderia ser TEST, SUITE ou GLOBAL
    ROBOT_LIBRARY_VERSION = '1.0.0'

    name: str
    pointer: int
    data: list

    def __init__(self, name: str = ""):
        self.name = name
        self.pointer = 0
        self.data = []
        logger.info("Uma nova pilha foi criada.")

    @keyword('Empilhar item na pilha')
    def push(self, item: any):
        self.data.append(item)
        self.pointer += 1
        logger.info("Item " + str(item) + " adicionado no topo da pilha.")

    @keyword('Retirar item da pilha')
    def pop(self):
        self.should_be_not_empty()
        item = self.data.pop(self.pointer - 1)
        self.pointer -= 1
        logger.info("Item " + item + " desempilhado.")
        return item

    @keyword('Limpar a pilha')
    def clear(self):
        self.data = []
        self.pointer = 0
        logger.info("A pilha agora está vazia.")

    @keyword('A pilha deve estar vazia')
    def should_be_empty(self):
        if len(self.data) != 0:
            raise Failure("A pilha não está vazia. Temos " + str(len(self.data)) + " itens empilhados.")

        logger.info("A pilha está vazia.")

    @keyword('A pilha não deve estar vazia')
    def should_be_not_empty(self):
        if len(self.data) == 0:
            raise Failure("A pilha está vazia.")

        logger.info("O pilha possui " + str(len(self.data)) + " itens empilhados.")

    @keyword('Criar pilha')
    def create(self):
        return StackLibrary()

    
    @keyword('Log pilha')
    def log_stack(self):
        """
        Show the stack content, top first, in the log file and in the console.
        """
        items = [repr(item) for item in reversed(self.data)]
        width = max([len(text) for text in items] + [len("(empty)")])
        border = "+-----+-" + "-" * width + "-+"

        title = f"Stack '{self.name}'" if self.name else "Stack"
        lines = [f"{title} with {len(self.data)} item(s):", border]
        for index, text in enumerate(items):
            position = len(items) - 1 - index
            marker = "  <- top" if index == 0 else ""
            lines.append(f"| {position:>3} | {text:<{width}} |{marker}")
        if not items:
            lines.append(f"|     | {'(empty)':<{width}} |")
        lines.append(border)

        text = "\n".join(lines)
        logger.info("<pre>" + html.escape(text) + "</pre>", html=True)
        logger.console("\n" + text)
