def log_result(
    algorithm,
    move,
    score,
    nodes,
    runtime
):

    print("==========")

    print(f"Algorithm : {algorithm}")
    print(f"Move      : {move}")
    print(f"Score     : {score}")
    print(f"Nodes     : {nodes}")
    print(f"Runtime   : {runtime:.4f}s")