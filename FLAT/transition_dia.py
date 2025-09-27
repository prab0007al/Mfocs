from graphviz import Digraph

# Create a directed graph
dfa = Digraph(format='png')
dfa.attr(rankdir='LR')  # Left to Right layout

# Add states
dfa.attr('node', shape='circle')  # Default shape for states
dfa.node('q0', 'q0 (start)', color='black')  # Initial state
dfa.node('q1', 'q1', color='black')         # Intermediate state
dfa.node('q2', 'q2 (accept)', shape='doublecircle', color='black')  # Accept state
dfa.node('q3', 'q3 (dead)', color='red')    # Dead state

# Add transitions
dfa.edge('q0', 'q1', label='0')
dfa.edge('q0', 'q3', label='1')
dfa.edge('q1', 'q2', label='1')
dfa.edge('q1', 'q3', label='0')
dfa.edge('q2', 'q2', label='0,1')
dfa.edge('q3', 'q3', label='0,1')

# Save and render the graph
output_path = '/mnt/data/dfa_diagram'
dfa.render(output_path, view=False)
print(f"DFA diagram saved at {output_path}.png")
