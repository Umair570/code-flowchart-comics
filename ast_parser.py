import ast

class CodeParser:
    def __init__(self, source_code):
        self.source_code = source_code
        
    def parse(self):
        try:
            tree = ast.parse(self.source_code)
            visitor = FlowchartVisitor()
            visitor.visit(tree)
            return visitor.steps
        except Exception as e:
            raise e

class FlowchartVisitor(ast.NodeVisitor):
    def __init__(self):
        self.steps = []
        self.depth = 0
        self.step_id = 0

    def _add(self, node_type, label, details=None):
        self.steps.append({
            "id": f"node-{self.step_id}",
            "type": node_type,
            "label": label,
            "depth": self.depth,
            "details": details or {}
        })
        self.step_id += 1

    def get_value(self, node):
        """Helper to get a readable string value from an AST node."""
        if isinstance(node, ast.Constant):
            return repr(node.value)
        elif isinstance(node, ast.Name):
            return node.id
        elif isinstance(node, ast.BinOp):
            return f"{self.get_value(node.left)} {self._op_to_str(node.op)} {self.get_value(node.right)}"
        elif isinstance(node, ast.Compare):
            left = self.get_value(node.left)
            ops = [self._cmp_op_to_str(op) for op in node.ops]
            comparators = [self.get_value(c) for c in node.comparators]
            return f"{left} {' '.join(ops)} {' '.join(comparators)}"
        elif isinstance(node, ast.Call):
             func_name = self.get_value(node.func)
             args = [self.get_value(a) for a in node.args]
             return f"{func_name}({', '.join(args)})"
        elif isinstance(node, ast.Attribute):
            return f"{self.get_value(node.value)}.{node.attr}"
        return "..."

    def _op_to_str(self, op):
        mapping = {ast.Add: '+', ast.Sub: '-', ast.Mult: '*', ast.Div: '/', ast.Mod: '%'}
        return mapping.get(type(op), '?')

    def _cmp_op_to_str(self, op):
        mapping = {ast.Eq: '==', ast.NotEq: '!=', ast.Lt: '<', ast.LtE: '<=', ast.Gt: '>', ast.GtE: '>='}
        return mapping.get(type(op), '?')

    def visit_FunctionDef(self, node):
        args = [arg.arg for arg in node.args.args]
        label = f"Start Function: {node.name}({', '.join(args)})"
        self._add("START", label, {"name": node.name})
        self.depth += 1
        self.generic_visit(node)
        self.depth -= 1
        # Implicit return if not present, but usually we just end the block visuals

    def visit_Assign(self, node):
        targets = [self.get_value(t) for t in node.targets]
        value = self.get_value(node.value)
        label = f"Set {', '.join(targets)} to {value}"
        self._add("PROCESS", label)

    def visit_AugAssign(self, node):
        target = self.get_value(node.target)
        op = self._op_to_str(node.op)
        value = self.get_value(node.value)
        # Convert += to readable text
        op_map = {'+': 'Increase', '-': 'Decrease', '*': 'Multiply', '/': 'Divide'}
        action = op_map.get(op, 'Update')
        label = f"{action} {target} by {value}"
        self._add("PROCESS", label)

    def visit_If(self, node):
        condition = self.get_value(node.test)
        self._add("DECISION", f"Is {condition}?", {"condition": condition})
        
        # True Branch
        self.depth += 1
        self._add("BRANCH_START", "True Branch (Yes)", {"branch": "yes"})
        for child in node.body:
            self.visit(child)
        self._add("BRANCH_END", "End True", {"branch": "yes"})
        self.depth -= 1

        # False Branch
        if node.orelse:
            self.depth += 1
            self._add("BRANCH_START", "False Branch (No)", {"branch": "no"})
            for child in node.orelse:
                self.visit(child)
            self._add("BRANCH_END", "End False", {"branch": "no"})
            self.depth -= 1

    def visit_For(self, node):
        target = self.get_value(node.target)
        iterable = self.get_value(node.iter)
        self._add("LOOP_START", f"For every {target} in {iterable}")
        
        self.depth += 1
        self.generic_visit(node)
        self.depth -= 1
        
        self._add("LOOP_END", "Loop Back")

    def visit_While(self, node):
        condition = self.get_value(node.test)
        self._add("LOOP_START", f"While {condition} is true")
        
        self.depth += 1
        self.generic_visit(node)
        self.depth -= 1
        
        self._add("LOOP_END", "Loop Back")

    def visit_Return(self, node):
        val = self.get_value(node.value) if node.value else "Nothing"
        self._add("END", f"Return {val}")

    def visit_Expr(self, node):
        if isinstance(node.value, ast.Call):
            # Special handling for print to look like Input/Output
            func_name = self.get_value(node.value.func)
            if func_name == 'print':
                args = [self.get_value(a) for a in node.value.args]
                self._add("IO", f"Print: {', '.join(args)}")
            else:
                self._add("PROCESS", f"Call {self.get_value(node.value)}")
