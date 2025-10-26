if __name__ == '__main__':
    scores = list(map(int, input('enter number:').split( )))
    
    # Step 1: Remove the highest score
    highest = max(scores)
    print("heighest number:",highest)
    print(scores)
    while highest in scores:
      scores.remove(highest)
    
    # Step 2: Get the new max (runner-up)
    runner_up = max(scores)
    print(runner_up)
