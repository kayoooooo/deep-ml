import math
def pass_at_k(tries, correct, k):
    # tries: how many answers the model wrote
    # correct: how many of them are right
    # k: how many different answers you pick at random
    # return the chance at least one of your k is right
    num = math.comb(tries - correct, k)
    denom = math.comb(tries, k)
    return 1 - num / denom
