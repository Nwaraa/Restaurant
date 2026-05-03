import random

num_cashiers = 1
num_cooks = 2
waiting_to_order = 0
waiting_for_food = 0
got_food = 0
total_of_costumers= 0

# Customers arrive every minute and line up to order.
for mins in range(300):
    waiting_to_order = waiting_to_order + random.randint(0, 6)

# Each cashier can take up to three orders per minute.
    new_orders = min(num_cashiers * 3, waiting_to_order)
    food_done = min(num_cooks * 1 , waiting_for_food)
    total_of_costumers += food_done
# After ordering, customers wait for their food to be made.
    waiting_to_order = waiting_to_order - new_orders
    waiting_for_food = waiting_for_food + new_orders - food_done
    
    print(str(waiting_to_order) + " customers waiting to order.")
    print(str(waiting_for_food) + " customers waiting for food.")
print(f'The total of costumers today in 5 hours was : {total_of_costumers}')
