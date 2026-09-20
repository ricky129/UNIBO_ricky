import dash
from dash import html, dcc, Input, Output, State
import dash_cytoscape as cyto

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None
        self.height = 1

class AVL:
    def __init__(self):
        self.root = None
        self.states = []
        self.all_nodes = []

    def generate_json_for_cytoscape(self):
        elements = []
        if not self.all_nodes: return elements
        
        # Asse X stabile tramite ordinamento
        sorted_keys = sorted([n.key for n in self.all_nodes])
        key_to_x = {k: i * 140 for i, k in enumerate(sorted_keys)}
        
        # Asse Y stabile tramite BFS (Top-Down)
        roots = [n for n in self.all_nodes if n.parent is None]
        depths = {}
        
        for r in roots:
            queue = [(r, 0)]
            visited = set()
            while queue:
                curr, d = queue.pop(0)
                if curr in visited: continue
                visited.add(curr)
                
                # Prende la profondità massima in caso di componenti disconnesse sovrapposte temporaneamente
                if curr.key not in depths or d > depths[curr.key]:
                    depths[curr.key] = d
                    
                if curr.left: queue.append((curr.left, d + 1))
                if curr.right: queue.append((curr.right, d + 1))
                
        for n in self.all_nodes:
            if n.key not in depths:
                depths[n.key] = 0

        for node in self.all_nodes:
            l_val = node.left.key if node.left else "-"
            r_val = node.right.key if node.right else "-"
            
            elements.append({
                'data': {
                    'id': str(node.key), 
                    'label': f"{node.key}\n(h={node.height})\nL:{l_val} R:{r_val}"
                },
                'position': {'x': key_to_x[node.key], 'y': depths[node.key] * 120}
            })
            
            if node.left:
                elements.append({'data': {'source': str(node.key), 'target': str(node.left.key)}})
            if node.right:
                elements.append({'data': {'source': str(node.key), 'target': str(node.right.key)}})
                
        return elements

    def update_height(self, node):
        left_h = node.left.height if node.left else 0
        right_h = node.right.height if node.right else 0
        node.height = max(left_h, right_h) + 1

    def left_rotate(self, u):
        v = u.right
        self.states.append({'action': f"Left Rotate ({u.key}): v = u.right", 'code': "v = u.right", 'tree': self.generate_json_for_cytoscape()})
        
        u.right = v.left
        self.states.append({'action': f"Left Rotate ({u.key}): u.right = v.left", 'code': "u.right = v.left", 'tree': self.generate_json_for_cytoscape()})
        
        if v.left is not None:
            v.left.parent = u
            self.states.append({'action': f"Left Rotate ({u.key}): v.left.parent = u", 'code': "v.left.parent = u", 'tree': self.generate_json_for_cytoscape()})
        
        v.parent = u.parent
        self.states.append({'action': f"Left Rotate ({u.key}): v.parent = u.parent", 'code': "v.parent = u.parent", 'tree': self.generate_json_for_cytoscape()})
        
        if u.parent is None:
            self.root = v
            self.states.append({'action': f"Left Rotate ({u.key}): T.root = v", 'code': "T.root = v", 'tree': self.generate_json_for_cytoscape()})
        elif u.parent.left == u:
            u.parent.left = v
            self.states.append({'action': f"Left Rotate ({u.key}): u.parent.left = v", 'code': "u.parent.left = v", 'tree': self.generate_json_for_cytoscape()})
        else:
            u.parent.right = v
            self.states.append({'action': f"Left Rotate ({u.key}): u.parent.right = v", 'code': "u.parent.right = v", 'tree': self.generate_json_for_cytoscape()})
            
        v.left = u
        self.states.append({'action': f"Left Rotate ({u.key}): v.left = u", 'code': "v.left = u", 'tree': self.generate_json_for_cytoscape()})
        
        u.parent = v
        self.states.append({'action': f"Left Rotate ({u.key}): u.parent = v", 'code': "u.parent = v", 'tree': self.generate_json_for_cytoscape()})
        
        self.update_height(u)
        self.states.append({'action': f"Left Rotate ({u.key}): update_height(u)", 'code': "self.update_height(u)", 'tree': self.generate_json_for_cytoscape()})
        
        self.update_height(v)
        self.states.append({'action': f"Left Rotate ({u.key}): update_height(v)", 'code': "self.update_height(v)", 'tree': self.generate_json_for_cytoscape()})

    def right_rotate(self, u):
        v = u.left
        self.states.append({'action': f"Right Rotate ({u.key}): v = u.left", 'code': "v = u.left", 'tree': self.generate_json_for_cytoscape()})
        
        u.left = v.right
        self.states.append({'action': f"Right Rotate ({u.key}): u.left = v.right", 'code': "u.left = v.right", 'tree': self.generate_json_for_cytoscape()})
        
        if v.right is not None:
            v.right.parent = u
            self.states.append({'action': f"Right Rotate ({u.key}): v.right.parent = u", 'code': "v.right.parent = u", 'tree': self.generate_json_for_cytoscape()})
        
        v.parent = u.parent
        self.states.append({'action': f"Right Rotate ({u.key}): v.parent = u.parent", 'code': "v.parent = u.parent", 'tree': self.generate_json_for_cytoscape()})
        
        if u.parent is None:
            self.root = v
            self.states.append({'action': f"Right Rotate ({u.key}): T.root = v", 'code': "T.root = v", 'tree': self.generate_json_for_cytoscape()})
        elif u.parent.left == u:
            u.parent.left = v
            self.states.append({'action': f"Right Rotate ({u.key}): u.parent.left = v", 'code': "u.parent.left = v", 'tree': self.generate_json_for_cytoscape()})
        else:
            u.parent.right = v
            self.states.append({'action': f"Right Rotate ({u.key}): u.parent.right = v", 'code': "u.parent.right = v", 'tree': self.generate_json_for_cytoscape()})
            
        v.right = u
        self.states.append({'action': f"Right Rotate ({u.key}): v.right = u", 'code': "v.right = u", 'tree': self.generate_json_for_cytoscape()})
        
        u.parent = v
        self.states.append({'action': f"Right Rotate ({u.key}): u.parent = v", 'code': "u.parent = v", 'tree': self.generate_json_for_cytoscape()})
        
        self.update_height(u)
        self.states.append({'action': f"Right Rotate ({u.key}): update_height(u)", 'code': "self.update_height(u)", 'tree': self.generate_json_for_cytoscape()})
        
        self.update_height(v)
        self.states.append({'action': f"Right Rotate ({u.key}): update_height(v)", 'code': "self.update_height(v)", 'tree': self.generate_json_for_cytoscape()})

    def get_balance(self, node):
        if not node: return 0
        return (node.left.height if node.left else 0) - (node.right.height if node.right else 0)

    def insert(self, key):
        if not self.root:
            self.root = Node(key)
            self.all_nodes.append(self.root)
            self.states.append({'action': f"Inserimento Radice: {key}", 'code': "self.root = Node(key)", 'tree': self.generate_json_for_cytoscape()})
            return

        node, parent = self.root, None
        while node:
            parent = node
            if key < node.key: node = node.left
            else: node = node.right

        new_node = Node(key)
        self.all_nodes.append(new_node)
        new_node.parent = parent
        if key < parent.key: parent.left = new_node
        else: parent.right = new_node
            
        self.states.append({'action': f"Inserimento collegato: {key}", 'code': "parent.left/right = new_node", 'tree': self.generate_json_for_cytoscape()})

        curr = new_node
        while curr:
            self.update_height(curr)
            balance = self.get_balance(curr)
            if balance > 1:
                if self.get_balance(curr.left) < 0: self.left_rotate(curr.left)
                self.right_rotate(curr)
                break
            if balance < -1:
                if self.get_balance(curr.right) > 0: self.right_rotate(curr.right)
                self.left_rotate(curr)
                break
            curr = curr.parent

t = AVL()
for key in [30, 20, 10, 40, 50, 25]:
    t.insert(key)

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Visualizzatore AVL Istruzione per Istruzione"),
    html.Div([
        html.Button("Indietro", id="btn-back", n_clicks=0, style={'margin-right': '10px'}),
        html.Button("Avanti", id="btn-next", n_clicks=0, style={'margin-right': '10px'}),
        dcc.Slider(0, len(t.states) - 1, 1, value=0, id="state-slider")
    ], style={'margin-bottom': '20px', 'width': '60%'}),
    html.H3(id="action-title"),
    html.Div([
        html.H4("Istruzione Corrente:"),
        html.Pre(id="code-display", style={
            'background-color': '#282c34', 'color': '#abb2bf', 'padding': '15px', 
            'border-radius': '5px', 'font-family': 'monospace', 'font-size': '16px',
            'white-space': 'pre-wrap', 'min-height': '120px'
        })
    ], style={'width': '30%', 'display': 'inline-block', 'vertical-align': 'top'}),
    html.Div([
        cyto.Cytoscape(
            id='cytoscape-avl',
            layout={'name': 'preset', 'animate': True, 'animationDuration': 400},
            style={'width': '100%', 'height': '600px'},
            elements=[],
            stylesheet=[
                {'selector': 'node', 'style': {
                    'label': 'data(label)', 'text-valign': 'center', 'text-halign': 'center', 
                    'background-color': '#0074D9', 'color': 'white', 'shape': 'circle', 
                    'width': '100px', 'height': '100px', 'text-wrap': 'wrap', 'font-size': '12px'
                }},
                {'selector': 'edge', 'style': {
                    'target-arrow-shape': 'triangle', 'line-color': '#999', 'target-arrow-color': '#999',
                    'curve-style': 'bezier'
                }}
            ]
        )
    ], style={'width': '65%', 'display': 'inline-block', 'margin-left': '2%'})
])

@app.callback(
    [Output("state-slider", "value"), Output("action-title", "children"), Output("code-display", "children"), Output("cytoscape-avl", "elements")],
    [Input("btn-back", "n_clicks"), Input("btn-next", "n_clicks"), Input("state-slider", "value")],
    [State("state-slider", "value")]
)
def update_state(btn_back, btn_next, slider_val, current_val):
    ctx = dash.callback_context
    trigger_id = "state-slider" if not ctx.triggered else ctx.triggered[0]["prop_id"].split(".")[0]

    if trigger_id == "btn-back" and current_val > 0: current_val -= 1
    elif trigger_id == "btn-next" and current_val < len(t.states) - 1: current_val += 1
    elif trigger_id == "state-slider": current_val = slider_val

    state = t.states[current_val]
    return current_val, f"Passo {current_val + 1}/{len(t.states)}: {state['action']}", state['code'], state['tree']

if __name__ == "__main__":
    app.run(debug=True)