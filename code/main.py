import networkx as nx
import itertools
import time
import matplotlib.pyplot as plt
import random

def brute_force_steiner(G, terminals):
    """Generates all combinations of non-terminal nodes. Absolute worst-case scaling."""
    non_terminals = set(G.nodes()) - set(terminals)
    best_cost = float('inf')
    
    for r in range(len(non_terminals) + 1):
        for subset in itertools.combinations(non_terminals, r):
            nodes = list(terminals) + list(subset)
            H = G.subgraph(nodes)
            if nx.is_connected(H):
                mst = nx.minimum_spanning_tree(H, weight='weight')
                cost = sum(d['weight'] for u, v, d in mst.edges(data=True))
                if cost < best_cost:
                    best_cost = cost
    return best_cost

def dreyfus_wagner(G, terminals):
    """Dynamic Programming. Exact, but exponential against the number of terminals."""
    apsp = dict(nx.all_pairs_dijkstra_path_length(G, weight='weight'))
    nodes = list(G.nodes())
    
    dp = {}
    for t in terminals:
        fs = frozenset([t])
        dp[fs] = {v: apsp[v].get(t, float('inf')) for v in nodes}
        
    for size in range(2, len(terminals) + 1):
        for subset in itertools.combinations(terminals, size):
            fs = frozenset(subset)
            dp[fs] = {}
            fixed = subset[0]
            others = subset[1:]
            
            splits = {u: float('inf') for u in nodes}
            for sub_size in range(1, len(subset)):
                for sub_comb in itertools.combinations(others, sub_size - 1):
                    x1 = frozenset([fixed] + list(sub_comb))
                    x2 = fs - x1
                    for u in nodes:
                        val = dp[x1][u] + dp[x2][u]
                        if val < splits[u]:
                            splits[u] = val
                            
            for v in nodes:
                min_val = float('inf')
                for u in nodes:
                    val = apsp[v].get(u, float('inf')) + splits[u]
                    if val < min_val:
                        min_val = val
                dp[fs][v] = min_val
                
    return dp[frozenset(terminals)][terminals[0]]

def kmb_heuristic(G, terminals):
    """2-Approximation polynomial time algorithm. The practical choice."""
    from networkx.algorithms.approximation import steiner_tree
    # NetworkX defaults to 'kou' (KMB) for the approximation method
    st = steiner_tree(G, terminals, weight='weight', method='kou')
    return sum(d.get('weight', 1) for u, v, d in st.edges(data=True))

def greedy_sph(G, terminals):
    """Shortest Path Heuristic. Fast but heavily prone to local minima."""
    terminals = list(terminals)
    tree_nodes = set([terminals[0]])
    unconnected = set(terminals[1:])
    tree_edges = set()
    
    while unconnected:
        best_dist = float('inf')
        best_path = []
        best_term = None
        
        for u in tree_nodes:
            for v in unconnected:
                try:
                    d, path = nx.single_source_dijkstra(G, u, v, weight='weight')
                    if d < best_dist:
                        best_dist = d
                        best_path = path
                        best_term = v
                except nx.NetworkXNoPath:
                    pass
                    
        if not best_term:
            break
            
        for i in range(len(best_path)-1):
            n1, n2 = best_path[i], best_path[i+1]
            if (n1, n2) not in tree_edges and (n2, n1) not in tree_edges:
                tree_edges.add((n1, n2))
                
        tree_nodes.update(best_path)
        unconnected.remove(best_term)
        
    return sum(G[u][v]['weight'] for u, v in tree_edges)

def benchmark():
    # Keep sizes small to prevent locking up the machine
    sizes = [6, 8, 10, 12, 14, 16] 
    
    results_time = { 'Brute Force': [], 'Dreyfus-Wagner': [], 'KMB (Approximation)': [], 'Greedy (SPH)': [] }
    results_cost = { 'Brute Force': [], 'Dreyfus-Wagner': [], 'KMB (Approximation)': [], 'Greedy (SPH)': [] }
    
    for n in sizes:
        # Create a random connected graph
        G = nx.fast_gnp_random_graph(n, 0.4, seed=42)
        while not nx.is_connected(G):
            G = nx.fast_gnp_random_graph(n, 0.4)
            
        for u, v in G.edges():
            G[u][v]['weight'] = random.randint(1, 10)
            
        num_terminals = max(3, int(n * 0.4))
        terminals = random.sample(list(G.nodes()), num_terminals)
        
        algos = {
            'Brute Force': brute_force_steiner,
            'Dreyfus-Wagner': dreyfus_wagner,
            'KMB (Approximation)': kmb_heuristic,
            'Greedy (SPH)': greedy_sph
        }
        
        for name, func in algos.items():
            start = time.perf_counter()
            cost = func(G, terminals)
            duration = time.perf_counter() - start
            
            results_time[name].append(duration)
            results_cost[name].append(cost)
            
    # Subplot Generation
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    for name in results_time:
        ax1.plot(sizes, results_time[name], marker='o', label=name)
        ax2.plot(sizes, results_cost[name], marker='s', label=name)
        
    ax1.set_title('Execution Time vs Graph Size (Log Scale)')
    ax1.set_xlabel('Number of Nodes |V|')
    ax1.set_ylabel('Time (seconds)')
    ax1.set_yscale('log')
    ax1.legend()
    ax1.grid(True, which="both", ls="--", alpha=0.5)
    
    ax2.set_title('Steiner Tree Cost vs Graph Size')
    ax2.set_xlabel('Number of Nodes |V|')
    ax2.set_ylabel('Tree Cost (Lower is Better)')
    ax2.legend()
    ax2.grid(True, ls="--", alpha=0.5)
    
    plt.tight_layout()
    plt.savefig('plot.png')

if __name__ == "__main__":
    benchmark()
