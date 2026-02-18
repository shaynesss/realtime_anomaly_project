import random

def generate_random_transaction():
    uk_postcodes = ["SW1A 1AA", "M1 1AE", "B1 1AA", "EH1 1AA", "G1 1AA", "L1 1AA", "LS1 1AA", "NE1 1AA"] 
    amount = random.randint(5, 2500)
    if random.random() < 0.1: 
        amount = random.randint(7500, 40000)
    
    postcode = random.choice(uk_postcodes)
         
    transaction = {
        "amount": amount,
        "postcode": postcode,
    }

    return transaction