def solution(edges):
    max_node = max(max(a,b) for a,b in edges)
    out_deg = [0] * (max_node + 1)
    in_deg = [0] * (max_node + 1)
    
    for a,b in edges:
        out_deg[a] += 1
        in_deg[b] += 1
        
    created = eigth = bar = 0
    
    for v in range(1, max_node + 1):
        if in_deg[v] == 0 and out_deg[v] >= 2:
            created = v
        elif out_deg[v] == 0 and in_deg[v] > 0:
            bar += 1
        elif out_deg[v] >= 2:
            eigth += 1
        else:
            continue
            
    donut = out_deg[created] - eigth - bar
    
    return [created, donut, bar, eigth]