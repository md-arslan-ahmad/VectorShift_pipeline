from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
from collections import defaultdict, deque

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Store the last submitted pipeline result
last_result = {
    "message": "No pipeline submitted yet",
    "num_nodes": 0,
    "num_edges": 0,
    "is_dag": False
}

class Pipeline(BaseModel):
    nodes: List[Dict[str, Any]]
    edges: List[Dict[str, Any]]

def check_is_dag(nodes, edges):
    graph = defaultdict(list)
    in_degree = {node['id']: 0 for node in nodes}
    
    for edge in edges:
        graph[edge['source']].append(edge['target'])
        in_degree[edge['target']] += 1
    
    queue = deque([n for n in in_degree if in_degree[n] == 0])
    visited = 0
    
    while queue:
        node = queue.popleft()
        visited += 1
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    return visited == len(nodes)

@app.get('/')
def read_root():
    return last_result

@app.post('/pipelines/parse')
def parse_pipeline(pipeline: Pipeline):
    global last_result
    
    num_nodes = len(pipeline.nodes)
    num_edges = len(pipeline.edges)
    is_dag = check_is_dag(pipeline.nodes, pipeline.edges)
    
    last_result = {
        "message": "Pipeline submitted successfully!",
        "num_nodes": num_nodes,
        "num_edges": num_edges,
        "is_dag": is_dag
    }
    
    print(f"\n=============================")
    print(f"Pipeline Submitted!")
    print(f"Total Nodes: {num_nodes}")
    print(f"Total Edges: {num_edges}")
    print(f"Is Valid DAG: {is_dag}")
    print(f"=============================\n")
    
    return last_result