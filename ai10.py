def monkey_banana(monkeys, bananas): 
    # Initialize a 2D table to store the maximum number of bananas collected 
    dp = [[0 for _ in range(bananas + 1)] for _ in range(monkeys + 1)] 
 
    # Fill the table using dynamic programming 
    for i in range(1, monkeys + 1): 
        for j in range(1, bananas + 1): 
            # If there are more bananas than monkeys, each monkey can collect one banana 
            if j >= i: 
                dp[i][j] = i + dp[i][j - i]
            else: 
                dp[i][j] = j 
 
    return dp[monkeys][bananas] 
 
# Test the dynamic programming algorithm 
monkeys = 3 
bananas = 10 
max_bananas = monkey_banana(monkeys, bananas) 
print(f"Maximum bananas collected: {max_bananas}") 
